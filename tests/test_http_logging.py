from __future__ import annotations

import json
import asyncio
import logging
from urllib.parse import parse_qs

import httpx
import pytest

from kernel import Kernel, AsyncKernel, BadRequestError, APIConnectionError
from kernel.lib.credentials import exchange_federation_assertion, async_exchange_federation_assertion
from kernel.lib.browser_routing.routing import BrowserRoute

BASE_URL = "https://api.test"
API_KEY = "synthetic-client-key"
REQUEST_BODY = {"name": "test", "password": "synthetic-request-password"}
REQUEST_HEADERS = {"Authorization": "Bearer synthetic-override", "X-Credential": "synthetic-custom-header"}
ISSUED_KEY = "synthetic-issued-key"
RESPONSE_COOKIE = "session=synthetic-cookie"


def _create_key(request: httpx.Request) -> httpx.Response:
    assert request.method == "POST"
    assert request.url.path == "/org/api_keys"
    assert request.url.params["token"] == "synthetic-query-token"
    for name, value in REQUEST_HEADERS.items():
        assert request.headers[name] == value
    assert json.loads(request.content) == REQUEST_BODY
    return httpx.Response(
        201,
        headers={"Set-Cookie": RESPONSE_COOKIE},
        json={"key": ISSUED_KEY},
        extensions={"reason_phrase": b"synthetic-response-reason"},
    )


@pytest.mark.parametrize("level", [logging.DEBUG, logging.WARNING])
def test_sync_sdk_http_logs(level: int, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(level)
    with Kernel(
        api_key=API_KEY, base_url=BASE_URL, http_client=httpx.Client(transport=httpx.MockTransport(_create_key))
    ) as client:
        response = client.api_keys.with_raw_response.create(
            name="test",
            extra_body={"password": REQUEST_BODY["password"]},
            extra_headers=REQUEST_HEADERS,
            extra_query={"token": "synthetic-query-token"},
        )
        assert response.parse().key == ISSUED_KEY
        assert response.headers["Set-Cookie"] == RESPONSE_COOKIE
    _assert_sdk_logs(level, caplog)


@pytest.mark.parametrize("level", [logging.DEBUG, logging.WARNING])
async def test_async_sdk_http_logs(level: int, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(level)
    async with AsyncKernel(
        api_key=API_KEY,
        base_url=BASE_URL,
        http_client=httpx.AsyncClient(transport=httpx.MockTransport(_create_key)),
    ) as client:
        response = await client.api_keys.with_raw_response.create(
            name="test",
            extra_body={"password": REQUEST_BODY["password"]},
            extra_headers=REQUEST_HEADERS,
            extra_query={"token": "synthetic-query-token"},
        )
        assert (await response.parse()).key == ISSUED_KEY
        assert response.headers["Set-Cookie"] == RESPONSE_COOKIE
    _assert_sdk_logs(level, caplog)


def _assert_sdk_logs(level: int, caplog: pytest.LogCaptureFixture) -> None:
    if level == logging.DEBUG:
        assert "Sending HTTP Request: POST" in caplog.text
        assert "HTTP Response: POST 201" in caplog.text
        assert "HTTP Request: POST 201" in caplog.text
    else:
        assert not caplog.records
    assert "synthetic-" not in caplog.text


@pytest.mark.parametrize("failure", ["status", "connection"])
def test_sdk_http_failure_logs(failure: str, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.DEBUG, logger="kernel")

    def handle(request: httpx.Request) -> httpx.Response:
        if failure == "connection":
            raise httpx.ConnectError("synthetic-connection-error", request=request)
        return httpx.Response(400, text="synthetic-error-body", headers={"Set-Cookie": RESPONSE_COOKIE})

    with Kernel(
        api_key=API_KEY,
        base_url=BASE_URL,
        max_retries=0,
        http_client=httpx.Client(transport=httpx.MockTransport(handle)),
    ) as client:
        with pytest.raises(BadRequestError if failure == "status" else APIConnectionError):
            client.get("/test", cast_to=object)

    assert "Sending HTTP Request: GET" in caplog.text
    assert ("HTTP Response: GET 400" if failure == "status" else "Raising connection error") in caplog.text
    assert "synthetic-" not in caplog.text


# httpx 0.23 emits its access logs at DEBUG.
HTTPX_ACCESS_LOG_LEVEL = logging.DEBUG if httpx.__version__.startswith("0.23.") else logging.INFO
TARGET = "https://destination.test/callback?token=destination%2Bsecret%26value"
ROUTE = BrowserRoute(session_id="session", base_url="https://browser.test/browser/kernel", jwt="session+secret&value")
CONTROL_URL = "https://control.test/path?ok=1"
REDIRECT = "https://browser.test/other-path?echo=redirect%2Bsecret"


def _browser_http(request: httpx.Request) -> httpx.Response:
    if request.url == httpx.URL(CONTROL_URL):
        return httpx.Response(204)
    if request.url == httpx.URL(REDIRECT):
        return httpx.Response(200, content=b"browser response", headers={"Set-Cookie": RESPONSE_COOKIE})
    assert request.method == "GET"
    assert request.url.path == "/browser/kernel/curl/raw"
    assert request.url.params["url"] == TARGET
    assert request.url.params["jwt"] == ROUTE.jwt
    assert request.url.params["timeout_ms"] == "50"
    assert "authorization" not in request.headers
    assert request.headers["x-target-header"] == "expected value"
    return httpx.Response(302, headers={"Location": REDIRECT})


@pytest.mark.parametrize("stream", [False, True])
def test_sync_browser_http_logs(stream: bool, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(HTTPX_ACCESS_LOG_LEVEL)
    http_client = httpx.Client(transport=httpx.MockTransport(_browser_http), follow_redirects=True)
    with Kernel(api_key=API_KEY, base_url=BASE_URL, http_client=http_client) as client:
        client.browser_route_cache.set(ROUTE)
        headers = {"x-target-header": "expected value"}
        if stream:
            with client.browsers.stream(
                "session", "GET", TARGET, headers=headers, params={"timeout_ms": 50}
            ) as response:
                assert response.read() == b"browser response"
                assert http_client.get(CONTROL_URL).status_code == 204
        else:
            response = client.browsers.request("session", "GET", TARGET, headers=headers, params={"timeout_ms": 50})
            assert response.content == b"browser response"
            assert http_client.get(CONTROL_URL).status_code == 204
        assert response.url == httpx.URL(REDIRECT)
        assert response.headers["Set-Cookie"] == RESPONSE_COOKIE
    _assert_browser_logs(caplog)


@pytest.mark.parametrize("stream", [False, True])
async def test_async_browser_http_logs(stream: bool, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(HTTPX_ACCESS_LOG_LEVEL)
    http_client = httpx.AsyncClient(transport=httpx.MockTransport(_browser_http), follow_redirects=True)
    async with AsyncKernel(api_key=API_KEY, base_url=BASE_URL, http_client=http_client) as client:
        client.browser_route_cache.set(ROUTE)
        headers = {"x-target-header": "expected value"}
        if stream:
            async with client.browsers.stream(
                "session", "GET", TARGET, headers=headers, params={"timeout_ms": 50}
            ) as response:
                assert await response.aread() == b"browser response"
                assert (await http_client.get(CONTROL_URL)).status_code == 204
        else:
            response = await client.browsers.request(
                "session", "GET", TARGET, headers=headers, params={"timeout_ms": 50}
            )
            assert response.content == b"browser response"
            assert (await http_client.get(CONTROL_URL)).status_code == 204
        assert response.url == httpx.URL(REDIRECT)
        assert response.headers["Set-Cookie"] == RESPONSE_COOKIE
    _assert_browser_logs(caplog)


def _assert_browser_logs(caplog: pytest.LogCaptureFixture) -> None:
    logs = [record.getMessage() for record in caplog.records if record.name in {"httpx", "httpx._client"}]
    assert logs[:2] == ["HTTP Request: GET 302", "HTTP Request: GET 200"]
    assert CONTROL_URL in logs[2]
    assert all("secret" not in log and "destination" not in log for log in logs)


def _direct_browser_http(request: httpx.Request) -> httpx.Response:
    assert request.method == "POST"
    assert request.url.path == "/browser/kernel/computer/screenshot"
    assert request.url.params["jwt"] == ROUTE.jwt
    assert "authorization" not in request.headers
    return httpx.Response(200, content=b"screenshot")


def test_sync_direct_browser_subresource_logs(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(HTTPX_ACCESS_LOG_LEVEL)
    http_client = httpx.Client(transport=httpx.MockTransport(_direct_browser_http))
    with Kernel(api_key=API_KEY, base_url=BASE_URL, http_client=http_client) as client:
        client.browser_route_cache.set(ROUTE)
        assert client.browsers.computer.capture_screenshot("session").read() == b"screenshot"
    assert "HTTP Request: POST 200" in caplog.text
    assert "secret" not in caplog.text


async def test_async_direct_browser_subresource_logs(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(HTTPX_ACCESS_LOG_LEVEL)
    http_client = httpx.AsyncClient(transport=httpx.MockTransport(_direct_browser_http))
    async with AsyncKernel(api_key=API_KEY, base_url=BASE_URL, http_client=http_client) as client:
        client.browser_route_cache.set(ROUTE)
        response = await client.browsers.computer.capture_screenshot("session")
        assert await response.read() == b"screenshot"
    assert "HTTP Request: POST 200" in caplog.text
    assert "secret" not in caplog.text


async def test_browser_log_filter_ends_for_background_tasks(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(HTTPX_ACCESS_LOG_LEVEL)
    request_finished = asyncio.Event()
    control_request: asyncio.Future[asyncio.Task[httpx.Response]] = asyncio.get_running_loop().create_future()

    async def fetch_control() -> httpx.Response:
        await request_finished.wait()
        return await http_client.get(CONTROL_URL)

    async def schedule_control_request(response: httpx.Response) -> None:
        if response.request.url.path.endswith("/curl/raw"):
            control_request.set_result(asyncio.create_task(fetch_control()))

    http_client = httpx.AsyncClient(
        transport=httpx.MockTransport(
            lambda request: httpx.Response(204 if request.url == httpx.URL(CONTROL_URL) else 200)
        ),
        event_hooks={"response": [schedule_control_request]},
    )
    async with AsyncKernel(api_key=API_KEY, base_url=BASE_URL, http_client=http_client) as client:
        client.browser_route_cache.set(ROUTE)
        assert (await client.browsers.request("session", "GET", TARGET)).status_code == 200
        request_finished.set()
        assert (await control_request.result()).status_code == 204

    assert "HTTP Request: GET 200" in caplog.text
    assert CONTROL_URL in caplog.text
    assert "secret" not in caplog.text


def _browser_curl_fallback(request: httpx.Request) -> httpx.Response:
    assert request.method == "POST"
    assert request.url.params["url"] == TARGET
    assert json.loads(request.content)["url"] == TARGET
    if request.url.host == "browser.test":
        assert request.url.path == "/browser/kernel/curl"
        assert request.url.params["jwt"] == ROUTE.jwt
        assert "authorization" not in request.headers
        return httpx.Response(401, headers={"retry-after-ms": "1"})

    assert request.url.path == "/browsers/session/curl"
    assert "jwt" not in request.url.params
    assert request.headers["authorization"] == f"Bearer {API_KEY}"
    return httpx.Response(200, json={"status_code": 200, "body": "browser response"})


@pytest.mark.parametrize("cached_route", [False, True])
def test_sync_control_plane_browser_curl_logs(cached_route: bool, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(HTTPX_ACCESS_LOG_LEVEL)
    http_client = httpx.Client(transport=httpx.MockTransport(_browser_curl_fallback))
    with Kernel(api_key=API_KEY, base_url=BASE_URL, http_client=http_client, max_retries=1) as client:
        if cached_route:
            client.browser_route_cache.set(ROUTE)
        response = client.browsers.curl("session", url=TARGET, extra_query={"url": TARGET})
        assert response.body == "browser response"

    if cached_route:
        assert "HTTP Request: POST 401" in caplog.text
    assert "HTTP Request: POST 200" in caplog.text
    assert "destination" not in caplog.text
    assert "secret" not in caplog.text


@pytest.mark.parametrize("cached_route", [False, True])
async def test_async_control_plane_browser_curl_logs(cached_route: bool, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(HTTPX_ACCESS_LOG_LEVEL)
    http_client = httpx.AsyncClient(transport=httpx.MockTransport(_browser_curl_fallback))
    async with AsyncKernel(api_key=API_KEY, base_url=BASE_URL, http_client=http_client, max_retries=1) as client:
        if cached_route:
            client.browser_route_cache.set(ROUTE)
        response = await client.browsers.curl("session", url=TARGET, extra_query={"url": TARGET})
        assert response.body == "browser response"

    if cached_route:
        assert "HTTP Request: POST 401" in caplog.text
    assert "HTTP Request: POST 200" in caplog.text
    assert "destination" not in caplog.text
    assert "secret" not in caplog.text


AUTH_GATEWAY = "https://auth.test/synthetic-gateway-key"


def _exchange_credential(request: httpx.Request) -> httpx.Response:
    assert request.method == "POST"
    assert str(request.url) == f"{AUTH_GATEWAY}/token"
    assert parse_qs(request.content.decode())["assertion"] == ["synthetic-identity-token"]
    assert "authorization" not in request.headers
    return httpx.Response(
        200,
        json={"access_token": "synthetic-access-token", "expires_in": 60},
        extensions={"reason_phrase": b"synthetic-response-reason"},
    )


def test_sync_credential_exchange_http_logs(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(HTTPX_ACCESS_LOG_LEVEL)
    with httpx.Client(transport=httpx.MockTransport(_exchange_credential)) as http_client:
        token = exchange_federation_assertion(
            assertion="synthetic-identity-token",
            federation_rule_id="test-rule",
            auth_base_url=AUTH_GATEWAY,
            http_client=http_client,
        )
        assert token.token == "synthetic-access-token"
    assert "HTTP Request: POST 200" in caplog.text
    assert "synthetic-" not in caplog.text


async def test_async_credential_exchange_http_logs(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(HTTPX_ACCESS_LOG_LEVEL)
    async with httpx.AsyncClient(transport=httpx.MockTransport(_exchange_credential)) as http_client:
        token = await async_exchange_federation_assertion(
            assertion="synthetic-identity-token",
            federation_rule_id="test-rule",
            auth_base_url=AUTH_GATEWAY,
            http_client=http_client,
        )
        assert token.token == "synthetic-access-token"
    assert "HTTP Request: POST 200" in caplog.text
    assert "synthetic-" not in caplog.text
