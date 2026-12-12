# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from kernel import Kernel, AsyncKernel
from tests.utils import assert_matches_type
from kernel.pagination import SyncOffsetPagination, AsyncOffsetPagination
from kernel.types.enterprise_managed_auth import (
    EnterpriseManagedAuthIssuer,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestIssuers:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Kernel) -> None:
        issuer = client.enterprise_managed_auth.issuers.create(
            issuer_kind="claude",
            issuer_url="x",
            name="x",
            project_scope_mode="selected_project",
        )
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Kernel) -> None:
        issuer = client.enterprise_managed_auth.issuers.create(
            issuer_kind="claude",
            issuer_url="x",
            name="x",
            project_scope_mode="selected_project",
            admin_policy_options=["string"],
            allowed_client_ids=["x"],
            enabled=True,
            jit_project_auto_create=True,
            member_policy_options=["string"],
            selected_project_id="selected_project_id",
            sso={
                "sso_connection_id": "x",
                "saml_name_qualifier": "saml_name_qualifier",
                "saml_nameid_format": "saml_nameid_format",
                "saml_sp_name_qualifier": "saml_sp_name_qualifier",
            },
        )
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Kernel) -> None:
        response = client.enterprise_managed_auth.issuers.with_raw_response.create(
            issuer_kind="claude",
            issuer_url="x",
            name="x",
            project_scope_mode="selected_project",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issuer = response.parse()
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Kernel) -> None:
        with client.enterprise_managed_auth.issuers.with_streaming_response.create(
            issuer_kind="claude",
            issuer_url="x",
            name="x",
            project_scope_mode="selected_project",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issuer = response.parse()
            assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Kernel) -> None:
        issuer = client.enterprise_managed_auth.issuers.retrieve(
            "id",
        )
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Kernel) -> None:
        response = client.enterprise_managed_auth.issuers.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issuer = response.parse()
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Kernel) -> None:
        with client.enterprise_managed_auth.issuers.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issuer = response.parse()
            assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.enterprise_managed_auth.issuers.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Kernel) -> None:
        issuer = client.enterprise_managed_auth.issuers.update(
            id="id",
            expected_version=1,
        )
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Kernel) -> None:
        issuer = client.enterprise_managed_auth.issuers.update(
            id="id",
            expected_version=1,
            admin_policy_options=["string"],
            allowed_client_ids=["x"],
            enabled=True,
            jit_project_auto_create=True,
            member_policy_options=["string"],
            name="x",
            project_scope_mode="selected_project",
            selected_project_id="selected_project_id",
            sso={
                "sso_connection_id": "x",
                "saml_name_qualifier": "saml_name_qualifier",
                "saml_nameid_format": "saml_nameid_format",
                "saml_sp_name_qualifier": "saml_sp_name_qualifier",
            },
        )
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Kernel) -> None:
        response = client.enterprise_managed_auth.issuers.with_raw_response.update(
            id="id",
            expected_version=1,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issuer = response.parse()
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Kernel) -> None:
        with client.enterprise_managed_auth.issuers.with_streaming_response.update(
            id="id",
            expected_version=1,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issuer = response.parse()
            assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.enterprise_managed_auth.issuers.with_raw_response.update(
                id="",
                expected_version=1,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Kernel) -> None:
        issuer = client.enterprise_managed_auth.issuers.list()
        assert_matches_type(SyncOffsetPagination[EnterpriseManagedAuthIssuer], issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Kernel) -> None:
        issuer = client.enterprise_managed_auth.issuers.list(
            limit=1,
            offset=0,
        )
        assert_matches_type(SyncOffsetPagination[EnterpriseManagedAuthIssuer], issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Kernel) -> None:
        response = client.enterprise_managed_auth.issuers.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issuer = response.parse()
        assert_matches_type(SyncOffsetPagination[EnterpriseManagedAuthIssuer], issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Kernel) -> None:
        with client.enterprise_managed_auth.issuers.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issuer = response.parse()
            assert_matches_type(SyncOffsetPagination[EnterpriseManagedAuthIssuer], issuer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Kernel) -> None:
        issuer = client.enterprise_managed_auth.issuers.delete(
            "id",
        )
        assert issuer is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Kernel) -> None:
        response = client.enterprise_managed_auth.issuers.with_raw_response.delete(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issuer = response.parse()
        assert issuer is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Kernel) -> None:
        with client.enterprise_managed_auth.issuers.with_streaming_response.delete(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issuer = response.parse()
            assert issuer is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.enterprise_managed_auth.issuers.with_raw_response.delete(
                "",
            )


class TestAsyncIssuers:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncKernel) -> None:
        issuer = await async_client.enterprise_managed_auth.issuers.create(
            issuer_kind="claude",
            issuer_url="x",
            name="x",
            project_scope_mode="selected_project",
        )
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncKernel) -> None:
        issuer = await async_client.enterprise_managed_auth.issuers.create(
            issuer_kind="claude",
            issuer_url="x",
            name="x",
            project_scope_mode="selected_project",
            admin_policy_options=["string"],
            allowed_client_ids=["x"],
            enabled=True,
            jit_project_auto_create=True,
            member_policy_options=["string"],
            selected_project_id="selected_project_id",
            sso={
                "sso_connection_id": "x",
                "saml_name_qualifier": "saml_name_qualifier",
                "saml_nameid_format": "saml_nameid_format",
                "saml_sp_name_qualifier": "saml_sp_name_qualifier",
            },
        )
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncKernel) -> None:
        response = await async_client.enterprise_managed_auth.issuers.with_raw_response.create(
            issuer_kind="claude",
            issuer_url="x",
            name="x",
            project_scope_mode="selected_project",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issuer = await response.parse()
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncKernel) -> None:
        async with async_client.enterprise_managed_auth.issuers.with_streaming_response.create(
            issuer_kind="claude",
            issuer_url="x",
            name="x",
            project_scope_mode="selected_project",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issuer = await response.parse()
            assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKernel) -> None:
        issuer = await async_client.enterprise_managed_auth.issuers.retrieve(
            "id",
        )
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKernel) -> None:
        response = await async_client.enterprise_managed_auth.issuers.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issuer = await response.parse()
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKernel) -> None:
        async with async_client.enterprise_managed_auth.issuers.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issuer = await response.parse()
            assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.enterprise_managed_auth.issuers.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncKernel) -> None:
        issuer = await async_client.enterprise_managed_auth.issuers.update(
            id="id",
            expected_version=1,
        )
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncKernel) -> None:
        issuer = await async_client.enterprise_managed_auth.issuers.update(
            id="id",
            expected_version=1,
            admin_policy_options=["string"],
            allowed_client_ids=["x"],
            enabled=True,
            jit_project_auto_create=True,
            member_policy_options=["string"],
            name="x",
            project_scope_mode="selected_project",
            selected_project_id="selected_project_id",
            sso={
                "sso_connection_id": "x",
                "saml_name_qualifier": "saml_name_qualifier",
                "saml_nameid_format": "saml_nameid_format",
                "saml_sp_name_qualifier": "saml_sp_name_qualifier",
            },
        )
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncKernel) -> None:
        response = await async_client.enterprise_managed_auth.issuers.with_raw_response.update(
            id="id",
            expected_version=1,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issuer = await response.parse()
        assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncKernel) -> None:
        async with async_client.enterprise_managed_auth.issuers.with_streaming_response.update(
            id="id",
            expected_version=1,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issuer = await response.parse()
            assert_matches_type(EnterpriseManagedAuthIssuer, issuer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.enterprise_managed_auth.issuers.with_raw_response.update(
                id="",
                expected_version=1,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKernel) -> None:
        issuer = await async_client.enterprise_managed_auth.issuers.list()
        assert_matches_type(AsyncOffsetPagination[EnterpriseManagedAuthIssuer], issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKernel) -> None:
        issuer = await async_client.enterprise_managed_auth.issuers.list(
            limit=1,
            offset=0,
        )
        assert_matches_type(AsyncOffsetPagination[EnterpriseManagedAuthIssuer], issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKernel) -> None:
        response = await async_client.enterprise_managed_auth.issuers.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issuer = await response.parse()
        assert_matches_type(AsyncOffsetPagination[EnterpriseManagedAuthIssuer], issuer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKernel) -> None:
        async with async_client.enterprise_managed_auth.issuers.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issuer = await response.parse()
            assert_matches_type(AsyncOffsetPagination[EnterpriseManagedAuthIssuer], issuer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncKernel) -> None:
        issuer = await async_client.enterprise_managed_auth.issuers.delete(
            "id",
        )
        assert issuer is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncKernel) -> None:
        response = await async_client.enterprise_managed_auth.issuers.with_raw_response.delete(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issuer = await response.parse()
        assert issuer is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncKernel) -> None:
        async with async_client.enterprise_managed_auth.issuers.with_streaming_response.delete(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issuer = await response.parse()
            assert issuer is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.enterprise_managed_auth.issuers.with_raw_response.delete(
                "",
            )
