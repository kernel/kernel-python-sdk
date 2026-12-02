from __future__ import annotations

from typing import IO, Any, Union, Mapping, cast
from contextlib import ExitStack, AsyncExitStack, contextmanager, asynccontextmanager
from collections.abc import Iterable, Iterator, AsyncIterator

import httpx

from .util import sanitize_curl_raw_params
from .routing import BrowserRoute, mark_direct_vm_headers, direct_vm_request_extensions
from ..._types import Body, Timeout, NotGiven, not_given
from ..._models import FinalRequestOptions
from ..._utils._logs import sdk_http_logging

BrowserRawContent = Union[bytes, bytearray, memoryview, str, IO[bytes], Iterable[bytes]]


def request_via_browser_route(
    parent: Any,
    route: BrowserRoute,
    method: str,
    url: str,
    *,
    content: BrowserRawContent | None = None,
    json: Body | None = None,
    headers: Mapping[str, str] | None = None,
    params: Mapping[str, object] | None = None,
    timeout: float | Timeout | None | NotGiven = not_given,
) -> httpx.Response:
    if json is not None and content is not None:
        raise TypeError("Passing both `json` and `content` is not supported")
    query: dict[str, object] = {**sanitize_curl_raw_params(params), "url": url, "jwt": route.jwt}
    options = FinalRequestOptions.construct(
        method=method.upper(),
        url=route.base_url.rstrip("/") + "/curl/raw",
        params=query,
        headers=mark_direct_vm_headers(headers),
        content=_normalize_binary_content(content),
        json_data=json,
        timeout=_normalize_timeout(timeout),
    )
    return cast(httpx.Response, parent.request(httpx.Response, options))


@contextmanager
def stream_via_browser_route(
    parent: Any,
    route: BrowserRoute,
    method: str,
    url: str,
    *,
    content: BrowserRawContent | None = None,
    headers: Mapping[str, str] | None = None,
    params: Mapping[str, object] | None = None,
    timeout: float | Timeout | None | NotGiven = not_given,
) -> Iterator[httpx.Response]:
    query: dict[str, Any] = sanitize_curl_raw_params(params)
    query["jwt"] = route.jwt
    query["url"] = url
    request_headers = {k: v for k, v in parent.default_headers.items() if isinstance(v, str)}
    if content is None:
        request_headers.pop("Content-Type", None)
    if headers:
        request_headers.update(headers)
    request_headers.pop("Authorization", None)
    effective_timeout = parent.timeout if isinstance(timeout, NotGiven) else timeout
    with ExitStack() as stack:
        with sdk_http_logging():
            response = stack.enter_context(
                parent._client.stream(
                    method.upper(),
                    route.base_url.rstrip("/") + "/curl/raw",
                    params=query,
                    headers=request_headers,
                    content=_normalize_binary_content(content),
                    timeout=_normalize_timeout(effective_timeout),
                    extensions=direct_vm_request_extensions(cache=parent.browser_route_cache),
                )
            )
        yield response


async def async_request_via_browser_route(
    parent: Any,
    route: BrowserRoute,
    method: str,
    url: str,
    *,
    content: BrowserRawContent | None = None,
    json: Body | None = None,
    headers: Mapping[str, str] | None = None,
    params: Mapping[str, object] | None = None,
    timeout: float | Timeout | None | NotGiven = not_given,
) -> httpx.Response:
    if json is not None and content is not None:
        raise TypeError("Passing both `json` and `content` is not supported")
    query: dict[str, object] = {**sanitize_curl_raw_params(params), "url": url, "jwt": route.jwt}
    options = FinalRequestOptions.construct(
        method=method.upper(),
        url=route.base_url.rstrip("/") + "/curl/raw",
        params=query,
        headers=mark_direct_vm_headers(headers),
        content=_normalize_binary_content(content),
        json_data=json,
        timeout=_normalize_timeout(timeout),
    )
    return cast(httpx.Response, await parent.request(httpx.Response, options))


@asynccontextmanager
async def async_stream_via_browser_route(
    parent: Any,
    route: BrowserRoute,
    method: str,
    url: str,
    *,
    content: BrowserRawContent | None = None,
    headers: Mapping[str, str] | None = None,
    params: Mapping[str, object] | None = None,
    timeout: float | Timeout | None | NotGiven = not_given,
) -> AsyncIterator[httpx.Response]:
    query: dict[str, Any] = sanitize_curl_raw_params(params)
    query["jwt"] = route.jwt
    query["url"] = url
    request_headers = {k: v for k, v in parent.default_headers.items() if isinstance(v, str)}
    if content is None:
        request_headers.pop("Content-Type", None)
    if headers:
        request_headers.update(headers)
    request_headers.pop("Authorization", None)
    effective_timeout = parent.timeout if isinstance(timeout, NotGiven) else timeout
    async with AsyncExitStack() as stack:
        with sdk_http_logging():
            response = await stack.enter_async_context(
                parent._client.stream(
                    method.upper(),
                    route.base_url.rstrip("/") + "/curl/raw",
                    params=query,
                    headers=request_headers,
                    content=_normalize_binary_content(content),
                    timeout=_normalize_timeout(effective_timeout),
                    extensions=direct_vm_request_extensions(cache=parent.browser_route_cache),
                )
            )
        yield response


def _normalize_timeout(timeout: float | Timeout | None | NotGiven) -> float | Timeout | None:
    return None if isinstance(timeout, NotGiven) else timeout


def _normalize_binary_content(content: BrowserRawContent | None) -> bytes | IO[bytes] | Iterable[bytes] | None:
    if content is None:
        return None
    if isinstance(content, str):
        return content.encode()
    if isinstance(content, bytearray):
        return bytes(content)
    if isinstance(content, memoryview):
        return content.tobytes()
    return content
