# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from kernel import Kernel, AsyncKernel
from tests.utils import assert_matches_type
from kernel.pagination import SyncOffsetPagination, AsyncOffsetPagination
from kernel.types.auth import (
    ManagedAuth,
    LoginResponse,
    SubmitFieldsResponse,
    ManagedAuthTimelineEvent,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestConnections:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Kernel) -> None:
        connection = client.auth.connections.create(
            domain="netflix.com",
            profile_name="user-123",
        )
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Kernel) -> None:
        connection = client.auth.connections.create(
            domain="netflix.com",
            profile_name="user-123",
            allowed_domains=["login.netflix.com", "auth.netflix.com"],
            auto_reauth=True,
            browser={
                "captcha_solver": {"enabled": True},
                "challenge_handling": {"enabled": True},
                "location": {"locale": "sv-SE"},
                "proxy": {
                    "id": "x",
                    "mode": "direct",
                    "name": "x",
                },
                "region": "us-east",
                "stealth": False,
                "telemetry": {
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
            },
            browser_telemetry={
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
            credential={
                "auto": True,
                "name": "my-netflix-creds",
                "path": "Personal/Netflix",
                "provider": "my-1p",
            },
            health_check_interval=3600,
            health_checks=True,
            hitl=False,
            login_url="https://netflix.com/login",
            proxy={
                "id": "id",
                "name": "name",
            },
            record_session=False,
            save_credentials=True,
        )
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Kernel) -> None:
        response = client.auth.connections.with_raw_response.create(
            domain="netflix.com",
            profile_name="user-123",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = response.parse()
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Kernel) -> None:
        with client.auth.connections.with_streaming_response.create(
            domain="netflix.com",
            profile_name="user-123",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = response.parse()
            assert_matches_type(ManagedAuth, connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Kernel) -> None:
        connection = client.auth.connections.retrieve(
            "id",
        )
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Kernel) -> None:
        response = client.auth.connections.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = response.parse()
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Kernel) -> None:
        with client.auth.connections.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = response.parse()
            assert_matches_type(ManagedAuth, connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.auth.connections.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Kernel) -> None:
        connection = client.auth.connections.update(
            id="id",
        )
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Kernel) -> None:
        connection = client.auth.connections.update(
            id="id",
            allowed_domains=["login.netflix.com", "auth.netflix.com"],
            auto_reauth=True,
            browser={
                "captcha_solver": {"enabled": True},
                "challenge_handling": {"enabled": True},
                "location": {"locale": "sv-SE"},
                "proxy": {
                    "id": "x",
                    "mode": "direct",
                    "name": "x",
                },
                "region": "us-east",
                "stealth": False,
                "telemetry": {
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
            },
            browser_telemetry={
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
            credential={
                "auto": True,
                "name": "my-netflix-creds",
                "path": "Personal/Netflix",
                "provider": "my-1p",
            },
            health_check_interval=3600,
            health_checks=True,
            hitl=False,
            login_url="https://netflix.com/login",
            proxy={
                "id": "id",
                "name": "name",
            },
            record_session=False,
            save_credentials=True,
        )
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Kernel) -> None:
        response = client.auth.connections.with_raw_response.update(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = response.parse()
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Kernel) -> None:
        with client.auth.connections.with_streaming_response.update(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = response.parse()
            assert_matches_type(ManagedAuth, connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.auth.connections.with_raw_response.update(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Kernel) -> None:
        connection = client.auth.connections.list()
        assert_matches_type(SyncOffsetPagination[ManagedAuth], connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Kernel) -> None:
        connection = client.auth.connections.list(
            domain="domain",
            limit=100,
            offset=0,
            profile_name="profile_name",
            query="query",
        )
        assert_matches_type(SyncOffsetPagination[ManagedAuth], connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Kernel) -> None:
        response = client.auth.connections.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = response.parse()
        assert_matches_type(SyncOffsetPagination[ManagedAuth], connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Kernel) -> None:
        with client.auth.connections.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = response.parse()
            assert_matches_type(SyncOffsetPagination[ManagedAuth], connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Kernel) -> None:
        connection = client.auth.connections.delete(
            "id",
        )
        assert connection is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Kernel) -> None:
        response = client.auth.connections.with_raw_response.delete(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = response.parse()
        assert connection is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Kernel) -> None:
        with client.auth.connections.with_streaming_response.delete(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = response.parse()
            assert connection is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.auth.connections.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_follow(self, client: Kernel) -> None:
        connection_stream = client.auth.connections.follow(
            "id",
        )
        connection_stream.response.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_follow(self, client: Kernel) -> None:
        response = client.auth.connections.with_raw_response.follow(
            "id",
        )

        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stream = response.parse()
        stream.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_follow(self, client: Kernel) -> None:
        with client.auth.connections.with_streaming_response.follow(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stream = response.parse()
            stream.close()

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_follow(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.auth.connections.with_raw_response.follow(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_login(self, client: Kernel) -> None:
        connection = client.auth.connections.login(
            id="id",
        )
        assert_matches_type(LoginResponse, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_login_with_all_params(self, client: Kernel) -> None:
        connection = client.auth.connections.login(
            id="id",
            browser={
                "captcha_solver": {"enabled": True},
                "challenge_handling": {"enabled": True},
                "location": {"locale": "sv-SE"},
                "proxy": {
                    "id": "x",
                    "mode": "direct",
                    "name": "x",
                },
                "region": "us-east",
                "stealth": False,
                "telemetry": {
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
            },
            browser_telemetry={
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
            proxy={
                "id": "id",
                "name": "name",
            },
            record_session=True,
            skill_mode="enabled",
        )
        assert_matches_type(LoginResponse, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_login(self, client: Kernel) -> None:
        response = client.auth.connections.with_raw_response.login(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = response.parse()
        assert_matches_type(LoginResponse, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_login(self, client: Kernel) -> None:
        with client.auth.connections.with_streaming_response.login(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = response.parse()
            assert_matches_type(LoginResponse, connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_login(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.auth.connections.with_raw_response.login(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_submit(self, client: Kernel) -> None:
        connection = client.auth.connections.submit(
            id="id",
        )
        assert_matches_type(SubmitFieldsResponse, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_submit_with_all_params(self, client: Kernel) -> None:
        connection = client.auth.connections.submit(
            id="id",
            field_values={
                "field_email": "user@example.com",
                "field_password": "secret",
            },
            fields={
                "email": "user@example.com",
                "password": "secret",
            },
            interaction_id="mai_abc123xyz",
            mfa_option_id="sms",
            selected_choice_id="google",
            sign_in_option_id="work-account",
            sso_button_selector="xpath=//button[contains(text(), 'Continue with Google')]",
            sso_provider="google",
        )
        assert_matches_type(SubmitFieldsResponse, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_submit(self, client: Kernel) -> None:
        response = client.auth.connections.with_raw_response.submit(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = response.parse()
        assert_matches_type(SubmitFieldsResponse, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_submit(self, client: Kernel) -> None:
        with client.auth.connections.with_streaming_response.submit(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = response.parse()
            assert_matches_type(SubmitFieldsResponse, connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_submit(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.auth.connections.with_raw_response.submit(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_timeline(self, client: Kernel) -> None:
        connection = client.auth.connections.timeline(
            id="id",
        )
        assert_matches_type(SyncOffsetPagination[ManagedAuthTimelineEvent], connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_timeline_with_all_params(self, client: Kernel) -> None:
        connection = client.auth.connections.timeline(
            id="id",
            limit=100,
            offset=0,
            type="login",
        )
        assert_matches_type(SyncOffsetPagination[ManagedAuthTimelineEvent], connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_timeline(self, client: Kernel) -> None:
        response = client.auth.connections.with_raw_response.timeline(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = response.parse()
        assert_matches_type(SyncOffsetPagination[ManagedAuthTimelineEvent], connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_timeline(self, client: Kernel) -> None:
        with client.auth.connections.with_streaming_response.timeline(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = response.parse()
            assert_matches_type(SyncOffsetPagination[ManagedAuthTimelineEvent], connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_timeline(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.auth.connections.with_raw_response.timeline(
                id="",
            )


class TestAsyncConnections:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.create(
            domain="netflix.com",
            profile_name="user-123",
        )
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.create(
            domain="netflix.com",
            profile_name="user-123",
            allowed_domains=["login.netflix.com", "auth.netflix.com"],
            auto_reauth=True,
            browser={
                "captcha_solver": {"enabled": True},
                "challenge_handling": {"enabled": True},
                "location": {"locale": "sv-SE"},
                "proxy": {
                    "id": "x",
                    "mode": "direct",
                    "name": "x",
                },
                "region": "us-east",
                "stealth": False,
                "telemetry": {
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
            },
            browser_telemetry={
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
            credential={
                "auto": True,
                "name": "my-netflix-creds",
                "path": "Personal/Netflix",
                "provider": "my-1p",
            },
            health_check_interval=3600,
            health_checks=True,
            hitl=False,
            login_url="https://netflix.com/login",
            proxy={
                "id": "id",
                "name": "name",
            },
            record_session=False,
            save_credentials=True,
        )
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncKernel) -> None:
        response = await async_client.auth.connections.with_raw_response.create(
            domain="netflix.com",
            profile_name="user-123",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = await response.parse()
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncKernel) -> None:
        async with async_client.auth.connections.with_streaming_response.create(
            domain="netflix.com",
            profile_name="user-123",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = await response.parse()
            assert_matches_type(ManagedAuth, connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.retrieve(
            "id",
        )
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKernel) -> None:
        response = await async_client.auth.connections.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = await response.parse()
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKernel) -> None:
        async with async_client.auth.connections.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = await response.parse()
            assert_matches_type(ManagedAuth, connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.auth.connections.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.update(
            id="id",
        )
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.update(
            id="id",
            allowed_domains=["login.netflix.com", "auth.netflix.com"],
            auto_reauth=True,
            browser={
                "captcha_solver": {"enabled": True},
                "challenge_handling": {"enabled": True},
                "location": {"locale": "sv-SE"},
                "proxy": {
                    "id": "x",
                    "mode": "direct",
                    "name": "x",
                },
                "region": "us-east",
                "stealth": False,
                "telemetry": {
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
            },
            browser_telemetry={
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
            credential={
                "auto": True,
                "name": "my-netflix-creds",
                "path": "Personal/Netflix",
                "provider": "my-1p",
            },
            health_check_interval=3600,
            health_checks=True,
            hitl=False,
            login_url="https://netflix.com/login",
            proxy={
                "id": "id",
                "name": "name",
            },
            record_session=False,
            save_credentials=True,
        )
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncKernel) -> None:
        response = await async_client.auth.connections.with_raw_response.update(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = await response.parse()
        assert_matches_type(ManagedAuth, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncKernel) -> None:
        async with async_client.auth.connections.with_streaming_response.update(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = await response.parse()
            assert_matches_type(ManagedAuth, connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.auth.connections.with_raw_response.update(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.list()
        assert_matches_type(AsyncOffsetPagination[ManagedAuth], connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.list(
            domain="domain",
            limit=100,
            offset=0,
            profile_name="profile_name",
            query="query",
        )
        assert_matches_type(AsyncOffsetPagination[ManagedAuth], connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKernel) -> None:
        response = await async_client.auth.connections.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = await response.parse()
        assert_matches_type(AsyncOffsetPagination[ManagedAuth], connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKernel) -> None:
        async with async_client.auth.connections.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = await response.parse()
            assert_matches_type(AsyncOffsetPagination[ManagedAuth], connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.delete(
            "id",
        )
        assert connection is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncKernel) -> None:
        response = await async_client.auth.connections.with_raw_response.delete(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = await response.parse()
        assert connection is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncKernel) -> None:
        async with async_client.auth.connections.with_streaming_response.delete(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = await response.parse()
            assert connection is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.auth.connections.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_follow(self, async_client: AsyncKernel) -> None:
        connection_stream = await async_client.auth.connections.follow(
            "id",
        )
        await connection_stream.response.aclose()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_follow(self, async_client: AsyncKernel) -> None:
        response = await async_client.auth.connections.with_raw_response.follow(
            "id",
        )

        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stream = await response.parse()
        await stream.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_follow(self, async_client: AsyncKernel) -> None:
        async with async_client.auth.connections.with_streaming_response.follow(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stream = await response.parse()
            await stream.close()

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_follow(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.auth.connections.with_raw_response.follow(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_login(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.login(
            id="id",
        )
        assert_matches_type(LoginResponse, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_login_with_all_params(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.login(
            id="id",
            browser={
                "captcha_solver": {"enabled": True},
                "challenge_handling": {"enabled": True},
                "location": {"locale": "sv-SE"},
                "proxy": {
                    "id": "x",
                    "mode": "direct",
                    "name": "x",
                },
                "region": "us-east",
                "stealth": False,
                "telemetry": {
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
            },
            browser_telemetry={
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
            proxy={
                "id": "id",
                "name": "name",
            },
            record_session=True,
            skill_mode="enabled",
        )
        assert_matches_type(LoginResponse, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_login(self, async_client: AsyncKernel) -> None:
        response = await async_client.auth.connections.with_raw_response.login(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = await response.parse()
        assert_matches_type(LoginResponse, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_login(self, async_client: AsyncKernel) -> None:
        async with async_client.auth.connections.with_streaming_response.login(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = await response.parse()
            assert_matches_type(LoginResponse, connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_login(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.auth.connections.with_raw_response.login(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_submit(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.submit(
            id="id",
        )
        assert_matches_type(SubmitFieldsResponse, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_submit_with_all_params(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.submit(
            id="id",
            field_values={
                "field_email": "user@example.com",
                "field_password": "secret",
            },
            fields={
                "email": "user@example.com",
                "password": "secret",
            },
            interaction_id="mai_abc123xyz",
            mfa_option_id="sms",
            selected_choice_id="google",
            sign_in_option_id="work-account",
            sso_button_selector="xpath=//button[contains(text(), 'Continue with Google')]",
            sso_provider="google",
        )
        assert_matches_type(SubmitFieldsResponse, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_submit(self, async_client: AsyncKernel) -> None:
        response = await async_client.auth.connections.with_raw_response.submit(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = await response.parse()
        assert_matches_type(SubmitFieldsResponse, connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_submit(self, async_client: AsyncKernel) -> None:
        async with async_client.auth.connections.with_streaming_response.submit(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = await response.parse()
            assert_matches_type(SubmitFieldsResponse, connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_submit(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.auth.connections.with_raw_response.submit(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_timeline(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.timeline(
            id="id",
        )
        assert_matches_type(AsyncOffsetPagination[ManagedAuthTimelineEvent], connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_timeline_with_all_params(self, async_client: AsyncKernel) -> None:
        connection = await async_client.auth.connections.timeline(
            id="id",
            limit=100,
            offset=0,
            type="login",
        )
        assert_matches_type(AsyncOffsetPagination[ManagedAuthTimelineEvent], connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_timeline(self, async_client: AsyncKernel) -> None:
        response = await async_client.auth.connections.with_raw_response.timeline(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        connection = await response.parse()
        assert_matches_type(AsyncOffsetPagination[ManagedAuthTimelineEvent], connection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_timeline(self, async_client: AsyncKernel) -> None:
        async with async_client.auth.connections.with_streaming_response.timeline(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            connection = await response.parse()
            assert_matches_type(AsyncOffsetPagination[ManagedAuthTimelineEvent], connection, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_timeline(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.auth.connections.with_raw_response.timeline(
                id="",
            )
