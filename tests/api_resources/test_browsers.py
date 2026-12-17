# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from kernel import Kernel, AsyncKernel
from tests.utils import assert_matches_type
from kernel.types import (
    Profile,
    BrowserReplResult,
    BrowserCurlResponse,
    BrowserListResponse,
    BrowserCreateResponse,
    BrowserUpdateResponse,
    BrowserRetrieveResponse,
)
from kernel.pagination import SyncPageTokenPagination, AsyncPageTokenPagination

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestBrowsers:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Kernel) -> None:
        browser = client.browsers.create()
        assert_matches_type(BrowserCreateResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Kernel) -> None:
        browser = client.browsers.create(
            bandwidth={
                "download_mbps": 50,
                "upload_mbps": 50,
            },
            captcha_solver={"enabled": True},
            challenge_handling={"enabled": True},
            chrome_policy={"foo": "bar"},
            extensions=[
                {
                    "id": "id",
                    "name": "name",
                }
            ],
            fingerprint={"os": "macos"},
            gpu=False,
            headless=False,
            invocation_id="rr33xuugxj9h0bkf1rdt2bet",
            kiosk_mode=True,
            location={
                "locale": "en-US",
                "timezone": "America/Los_Angeles",
            },
            memory="8GiB",
            name="checkout-flow-1",
            network={
                "allowed_hosts": ["example.com", "*.example.com"],
                "private_hosts": ["*.example.ts.net", "100.64.0.0/10"],
                "proxy_routes": [
                    {
                        "hosts": ["string"],
                        "proxy": {
                            "id": "x",
                            "name": "x",
                        },
                    }
                ],
            },
            platform={"os": "linux"},
            profile={
                "id": "id",
                "name": "name",
                "save_changes": True,
            },
            proxy={
                "id": "x",
                "mode": "direct",
                "name": "x",
            },
            proxy_id="proxy_id",
            region="us-east",
            standby_idle_timeout_seconds=10,
            start_replay=True,
            start_url="https://example.com",
            stealth=True,
            tags={
                "team": "backend",
                "env": "staging",
            },
            telemetry={
                "browser": {
                    "captcha": {"enabled": True},
                    "connection": {"enabled": True},
                    "console": {"enabled": True},
                    "control": {
                        "cdp": {"excluded_methods": ["Input.dispatchMouseEvent"]},
                        "enabled": True,
                    },
                    "interaction": {"enabled": True},
                    "network": {"enabled": True},
                    "page": {"enabled": True},
                    "platform": {"enabled": True},
                    "screenshot": {"enabled": True},
                    "system": {"enabled": True},
                },
                "enabled": True,
                "export": {
                    "otlp": {
                        "destination": {
                            "id": "id",
                            "name": "name",
                        },
                        "enabled": True,
                    }
                },
                "storage": {"enabled": True},
            },
            timeout_seconds=10,
            vaults=[
                {
                    "id": "id",
                    "name": "x",
                }
            ],
            video_memory="3GiB",
            viewport={
                "height": 800,
                "width": 1280,
                "refresh_rate": 60,
            },
        )
        assert_matches_type(BrowserCreateResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Kernel) -> None:
        response = client.browsers.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = response.parse()
        assert_matches_type(BrowserCreateResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Kernel) -> None:
        with client.browsers.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = response.parse()
            assert_matches_type(BrowserCreateResponse, browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Kernel) -> None:
        browser = client.browsers.retrieve(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        )
        assert_matches_type(BrowserRetrieveResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Kernel) -> None:
        browser = client.browsers.retrieve(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            include_cost=True,
            include_deleted=True,
        )
        assert_matches_type(BrowserRetrieveResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Kernel) -> None:
        response = client.browsers.with_raw_response.retrieve(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = response.parse()
        assert_matches_type(BrowserRetrieveResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Kernel) -> None:
        with client.browsers.with_streaming_response.retrieve(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = response.parse()
            assert_matches_type(BrowserRetrieveResponse, browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.browsers.with_raw_response.retrieve(
                id_or_name="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Kernel) -> None:
        browser = client.browsers.update(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        )
        assert_matches_type(BrowserUpdateResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Kernel) -> None:
        browser = client.browsers.update(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            bandwidth={
                "download_mbps": 50,
                "upload_mbps": 50,
            },
            captcha_solver_enabled=True,
            challenge_handling_enabled=True,
            disable_default_proxy=True,
            location={
                "locale": "en-US",
                "timezone": "America/Los_Angeles",
            },
            name="checkout-flow-1",
            network={
                "allowed_hosts": ["example.com", "*.example.com"],
                "expected_allowlist_revision": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "mutation_id": "mutation_id",
            },
            profile={
                "id": "id",
                "name": "name",
                "save_changes": True,
            },
            proxy={
                "id": "x",
                "mode": "direct",
                "name": "x",
            },
            proxy_id="proxy_id",
            standby_idle_timeout_seconds=10,
            start_url="https://example.com",
            tags={
                "team": "backend",
                "env": "staging",
            },
            telemetry={
                "browser": {
                    "captcha": {"enabled": True},
                    "connection": {"enabled": True},
                    "console": {"enabled": True},
                    "control": {
                        "cdp": {"excluded_methods": ["Input.dispatchMouseEvent"]},
                        "enabled": True,
                    },
                    "interaction": {"enabled": True},
                    "network": {"enabled": True},
                    "page": {"enabled": True},
                    "platform": {"enabled": True},
                    "screenshot": {"enabled": True},
                    "system": {"enabled": True},
                },
                "enabled": True,
                "export": {
                    "otlp": {
                        "destination": {
                            "id": "id",
                            "name": "name",
                        },
                        "enabled": True,
                    }
                },
                "storage": {"enabled": True},
            },
            viewport={
                "height": 800,
                "width": 1280,
                "refresh_rate": 60,
                "force": True,
            },
        )
        assert_matches_type(BrowserUpdateResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Kernel) -> None:
        response = client.browsers.with_raw_response.update(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = response.parse()
        assert_matches_type(BrowserUpdateResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Kernel) -> None:
        with client.browsers.with_streaming_response.update(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = response.parse()
            assert_matches_type(BrowserUpdateResponse, browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.browsers.with_raw_response.update(
                id_or_name="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Kernel) -> None:
        browser = client.browsers.list()
        assert_matches_type(SyncPageTokenPagination[BrowserListResponse], browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Kernel) -> None:
        browser = client.browsers.list(
            include_deleted=True,
            limit=1,
            offset=0,
            page_token="page_token",
            query="query",
            region="us-east",
            status="active",
            tags={"foo": "string"},
        )
        assert_matches_type(SyncPageTokenPagination[BrowserListResponse], browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Kernel) -> None:
        response = client.browsers.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = response.parse()
        assert_matches_type(SyncPageTokenPagination[BrowserListResponse], browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Kernel) -> None:
        with client.browsers.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = response.parse()
            assert_matches_type(SyncPageTokenPagination[BrowserListResponse], browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_curl(self, client: Kernel) -> None:
        browser = client.browsers.curl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            url="url",
        )
        assert_matches_type(BrowserCurlResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_curl_with_all_params(self, client: Kernel) -> None:
        browser = client.browsers.curl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            url="url",
            body="body",
            headers={"foo": "string"},
            method="GET",
            response_encoding="utf8",
            timeout_ms=1000,
        )
        assert_matches_type(BrowserCurlResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_curl(self, client: Kernel) -> None:
        response = client.browsers.with_raw_response.curl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            url="url",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = response.parse()
        assert_matches_type(BrowserCurlResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_curl(self, client: Kernel) -> None:
        with client.browsers.with_streaming_response.curl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            url="url",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = response.parse()
            assert_matches_type(BrowserCurlResponse, browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_curl(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.browsers.with_raw_response.curl(
                id_or_name="",
                url="url",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_by_id(self, client: Kernel) -> None:
        browser = client.browsers.delete_by_id(
            "htzv5orfit78e1m2biiifpbv",
        )
        assert browser is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete_by_id(self, client: Kernel) -> None:
        response = client.browsers.with_raw_response.delete_by_id(
            "htzv5orfit78e1m2biiifpbv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = response.parse()
        assert browser is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete_by_id(self, client: Kernel) -> None:
        with client.browsers.with_streaming_response.delete_by_id(
            "htzv5orfit78e1m2biiifpbv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = response.parse()
            assert browser is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete_by_id(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.browsers.with_raw_response.delete_by_id(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_load_extensions(self, client: Kernel) -> None:
        browser = client.browsers.load_extensions(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            extensions=[
                {
                    "name": "name",
                    "zip_file": b"Example data",
                }
            ],
        )
        assert browser is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_load_extensions(self, client: Kernel) -> None:
        response = client.browsers.with_raw_response.load_extensions(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            extensions=[
                {
                    "name": "name",
                    "zip_file": b"Example data",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = response.parse()
        assert browser is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_load_extensions(self, client: Kernel) -> None:
        with client.browsers.with_streaming_response.load_extensions(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            extensions=[
                {
                    "name": "name",
                    "zip_file": b"Example data",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = response.parse()
            assert browser is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_load_extensions(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.browsers.with_raw_response.load_extensions(
                id_or_name="",
                extensions=[
                    {
                        "name": "name",
                        "zip_file": b"Example data",
                    }
                ],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_repl(self, client: Kernel) -> None:
        browser = client.browsers.repl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            code="code",
        )
        assert_matches_type(BrowserReplResult, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_repl_with_all_params(self, client: Kernel) -> None:
        browser = client.browsers.repl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            code="code",
            reset=True,
            timeout_sec=1,
        )
        assert_matches_type(BrowserReplResult, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_repl(self, client: Kernel) -> None:
        response = client.browsers.with_raw_response.repl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            code="code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = response.parse()
        assert_matches_type(BrowserReplResult, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_repl(self, client: Kernel) -> None:
        with client.browsers.with_streaming_response.repl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            code="code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = response.parse()
            assert_matches_type(BrowserReplResult, browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_repl(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.browsers.with_raw_response.repl(
                id_or_name="",
                code="code",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_save_profile(self, client: Kernel) -> None:
        browser = client.browsers.save_profile(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        )
        assert_matches_type(Profile, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_save_profile_with_all_params(self, client: Kernel) -> None:
        browser = client.browsers.save_profile(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            id="x",
            name="name",
        )
        assert_matches_type(Profile, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_save_profile(self, client: Kernel) -> None:
        response = client.browsers.with_raw_response.save_profile(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = response.parse()
        assert_matches_type(Profile, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_save_profile(self, client: Kernel) -> None:
        with client.browsers.with_streaming_response.save_profile(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = response.parse()
            assert_matches_type(Profile, browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_save_profile(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.browsers.with_raw_response.save_profile(
                id_or_name="",
            )


class TestAsyncBrowsers:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.create()
        assert_matches_type(BrowserCreateResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.create(
            bandwidth={
                "download_mbps": 50,
                "upload_mbps": 50,
            },
            captcha_solver={"enabled": True},
            challenge_handling={"enabled": True},
            chrome_policy={"foo": "bar"},
            extensions=[
                {
                    "id": "id",
                    "name": "name",
                }
            ],
            fingerprint={"os": "macos"},
            gpu=False,
            headless=False,
            invocation_id="rr33xuugxj9h0bkf1rdt2bet",
            kiosk_mode=True,
            location={
                "locale": "en-US",
                "timezone": "America/Los_Angeles",
            },
            memory="8GiB",
            name="checkout-flow-1",
            network={
                "allowed_hosts": ["example.com", "*.example.com"],
                "private_hosts": ["*.example.ts.net", "100.64.0.0/10"],
                "proxy_routes": [
                    {
                        "hosts": ["string"],
                        "proxy": {
                            "id": "x",
                            "name": "x",
                        },
                    }
                ],
            },
            platform={"os": "linux"},
            profile={
                "id": "id",
                "name": "name",
                "save_changes": True,
            },
            proxy={
                "id": "x",
                "mode": "direct",
                "name": "x",
            },
            proxy_id="proxy_id",
            region="us-east",
            standby_idle_timeout_seconds=10,
            start_replay=True,
            start_url="https://example.com",
            stealth=True,
            tags={
                "team": "backend",
                "env": "staging",
            },
            telemetry={
                "browser": {
                    "captcha": {"enabled": True},
                    "connection": {"enabled": True},
                    "console": {"enabled": True},
                    "control": {
                        "cdp": {"excluded_methods": ["Input.dispatchMouseEvent"]},
                        "enabled": True,
                    },
                    "interaction": {"enabled": True},
                    "network": {"enabled": True},
                    "page": {"enabled": True},
                    "platform": {"enabled": True},
                    "screenshot": {"enabled": True},
                    "system": {"enabled": True},
                },
                "enabled": True,
                "export": {
                    "otlp": {
                        "destination": {
                            "id": "id",
                            "name": "name",
                        },
                        "enabled": True,
                    }
                },
                "storage": {"enabled": True},
            },
            timeout_seconds=10,
            vaults=[
                {
                    "id": "id",
                    "name": "x",
                }
            ],
            video_memory="3GiB",
            viewport={
                "height": 800,
                "width": 1280,
                "refresh_rate": 60,
            },
        )
        assert_matches_type(BrowserCreateResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncKernel) -> None:
        response = await async_client.browsers.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = await response.parse()
        assert_matches_type(BrowserCreateResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncKernel) -> None:
        async with async_client.browsers.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = await response.parse()
            assert_matches_type(BrowserCreateResponse, browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.retrieve(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        )
        assert_matches_type(BrowserRetrieveResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.retrieve(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            include_cost=True,
            include_deleted=True,
        )
        assert_matches_type(BrowserRetrieveResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKernel) -> None:
        response = await async_client.browsers.with_raw_response.retrieve(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = await response.parse()
        assert_matches_type(BrowserRetrieveResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKernel) -> None:
        async with async_client.browsers.with_streaming_response.retrieve(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = await response.parse()
            assert_matches_type(BrowserRetrieveResponse, browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.browsers.with_raw_response.retrieve(
                id_or_name="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.update(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        )
        assert_matches_type(BrowserUpdateResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.update(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            bandwidth={
                "download_mbps": 50,
                "upload_mbps": 50,
            },
            captcha_solver_enabled=True,
            challenge_handling_enabled=True,
            disable_default_proxy=True,
            location={
                "locale": "en-US",
                "timezone": "America/Los_Angeles",
            },
            name="checkout-flow-1",
            network={
                "allowed_hosts": ["example.com", "*.example.com"],
                "expected_allowlist_revision": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "mutation_id": "mutation_id",
            },
            profile={
                "id": "id",
                "name": "name",
                "save_changes": True,
            },
            proxy={
                "id": "x",
                "mode": "direct",
                "name": "x",
            },
            proxy_id="proxy_id",
            standby_idle_timeout_seconds=10,
            start_url="https://example.com",
            tags={
                "team": "backend",
                "env": "staging",
            },
            telemetry={
                "browser": {
                    "captcha": {"enabled": True},
                    "connection": {"enabled": True},
                    "console": {"enabled": True},
                    "control": {
                        "cdp": {"excluded_methods": ["Input.dispatchMouseEvent"]},
                        "enabled": True,
                    },
                    "interaction": {"enabled": True},
                    "network": {"enabled": True},
                    "page": {"enabled": True},
                    "platform": {"enabled": True},
                    "screenshot": {"enabled": True},
                    "system": {"enabled": True},
                },
                "enabled": True,
                "export": {
                    "otlp": {
                        "destination": {
                            "id": "id",
                            "name": "name",
                        },
                        "enabled": True,
                    }
                },
                "storage": {"enabled": True},
            },
            viewport={
                "height": 800,
                "width": 1280,
                "refresh_rate": 60,
                "force": True,
            },
        )
        assert_matches_type(BrowserUpdateResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncKernel) -> None:
        response = await async_client.browsers.with_raw_response.update(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = await response.parse()
        assert_matches_type(BrowserUpdateResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncKernel) -> None:
        async with async_client.browsers.with_streaming_response.update(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = await response.parse()
            assert_matches_type(BrowserUpdateResponse, browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.browsers.with_raw_response.update(
                id_or_name="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.list()
        assert_matches_type(AsyncPageTokenPagination[BrowserListResponse], browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.list(
            include_deleted=True,
            limit=1,
            offset=0,
            page_token="page_token",
            query="query",
            region="us-east",
            status="active",
            tags={"foo": "string"},
        )
        assert_matches_type(AsyncPageTokenPagination[BrowserListResponse], browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKernel) -> None:
        response = await async_client.browsers.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = await response.parse()
        assert_matches_type(AsyncPageTokenPagination[BrowserListResponse], browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKernel) -> None:
        async with async_client.browsers.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = await response.parse()
            assert_matches_type(AsyncPageTokenPagination[BrowserListResponse], browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_curl(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.curl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            url="url",
        )
        assert_matches_type(BrowserCurlResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_curl_with_all_params(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.curl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            url="url",
            body="body",
            headers={"foo": "string"},
            method="GET",
            response_encoding="utf8",
            timeout_ms=1000,
        )
        assert_matches_type(BrowserCurlResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_curl(self, async_client: AsyncKernel) -> None:
        response = await async_client.browsers.with_raw_response.curl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            url="url",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = await response.parse()
        assert_matches_type(BrowserCurlResponse, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_curl(self, async_client: AsyncKernel) -> None:
        async with async_client.browsers.with_streaming_response.curl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            url="url",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = await response.parse()
            assert_matches_type(BrowserCurlResponse, browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_curl(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.browsers.with_raw_response.curl(
                id_or_name="",
                url="url",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_by_id(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.delete_by_id(
            "htzv5orfit78e1m2biiifpbv",
        )
        assert browser is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete_by_id(self, async_client: AsyncKernel) -> None:
        response = await async_client.browsers.with_raw_response.delete_by_id(
            "htzv5orfit78e1m2biiifpbv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = await response.parse()
        assert browser is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete_by_id(self, async_client: AsyncKernel) -> None:
        async with async_client.browsers.with_streaming_response.delete_by_id(
            "htzv5orfit78e1m2biiifpbv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = await response.parse()
            assert browser is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete_by_id(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.browsers.with_raw_response.delete_by_id(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_load_extensions(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.load_extensions(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            extensions=[
                {
                    "name": "name",
                    "zip_file": b"Example data",
                }
            ],
        )
        assert browser is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_load_extensions(self, async_client: AsyncKernel) -> None:
        response = await async_client.browsers.with_raw_response.load_extensions(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            extensions=[
                {
                    "name": "name",
                    "zip_file": b"Example data",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = await response.parse()
        assert browser is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_load_extensions(self, async_client: AsyncKernel) -> None:
        async with async_client.browsers.with_streaming_response.load_extensions(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            extensions=[
                {
                    "name": "name",
                    "zip_file": b"Example data",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = await response.parse()
            assert browser is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_load_extensions(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.browsers.with_raw_response.load_extensions(
                id_or_name="",
                extensions=[
                    {
                        "name": "name",
                        "zip_file": b"Example data",
                    }
                ],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_repl(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.repl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            code="code",
        )
        assert_matches_type(BrowserReplResult, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_repl_with_all_params(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.repl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            code="code",
            reset=True,
            timeout_sec=1,
        )
        assert_matches_type(BrowserReplResult, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_repl(self, async_client: AsyncKernel) -> None:
        response = await async_client.browsers.with_raw_response.repl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            code="code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = await response.parse()
        assert_matches_type(BrowserReplResult, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_repl(self, async_client: AsyncKernel) -> None:
        async with async_client.browsers.with_streaming_response.repl(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            code="code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = await response.parse()
            assert_matches_type(BrowserReplResult, browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_repl(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.browsers.with_raw_response.repl(
                id_or_name="",
                code="code",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_save_profile(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.save_profile(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        )
        assert_matches_type(Profile, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_save_profile_with_all_params(self, async_client: AsyncKernel) -> None:
        browser = await async_client.browsers.save_profile(
            id_or_name="htzv5orfit78e1m2biiifpbv",
            id="x",
            name="name",
        )
        assert_matches_type(Profile, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_save_profile(self, async_client: AsyncKernel) -> None:
        response = await async_client.browsers.with_raw_response.save_profile(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = await response.parse()
        assert_matches_type(Profile, browser, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_save_profile(self, async_client: AsyncKernel) -> None:
        async with async_client.browsers.with_streaming_response.save_profile(
            id_or_name="htzv5orfit78e1m2biiifpbv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = await response.parse()
            assert_matches_type(Profile, browser, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_save_profile(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.browsers.with_raw_response.save_profile(
                id_or_name="",
            )
