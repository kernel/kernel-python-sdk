# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from kernel import Kernel, AsyncKernel
from tests.utils import assert_matches_type
from kernel._utils import parse_datetime
from kernel.types.vaults import (
    VaultItem,
    ItemListResponse,
    ItemEventsResponse,
    VaultItemOperationResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestItems:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Kernel) -> None:
        item = client.vaults.items.retrieve(
            key="x",
            id_or_name="id_or_name",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Kernel) -> None:
        item = client.vaults.items.retrieve(
            key="x",
            id_or_name="id_or_name",
            expand=["payment_methods"],
            wait=0,
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.retrieve(
            key="x",
            id_or_name="id_or_name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.retrieve(
            key="x",
            id_or_name="id_or_name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.retrieve(
                key="x",
                id_or_name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.retrieve(
                key="",
                id_or_name="id_or_name",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_1(self, client: Kernel) -> None:
        item = client.vaults.items.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_1(self, client: Kernel) -> None:
        item = client.vaults.items.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
                "line_items": [
                    {
                        "name": "name",
                        "description": "description",
                        "image_url": "image_url",
                        "product_url": "product_url",
                        "quantity": 1,
                        "sku": "sku",
                        "totals": [
                            {
                                "amount": 0,
                                "display_text": "display_text",
                                "type": "type",
                            }
                        ],
                        "unit_amount": 0,
                        "url": "url",
                    }
                ],
                "metadata": {"foo": "string"},
                "recurring": {
                    "interval": "day",
                    "interval_count": 1,
                },
                "totals": [
                    {
                        "amount": 0,
                        "display_text": "display_text",
                        "type": "type",
                    }
                ],
            },
            type="card",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_1(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_1(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_1(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.update(
                key="x",
                id_or_name="",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.update(
                key="",
                id_or_name="id_or_name",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_2(self, client: Kernel) -> None:
        item = client.vaults.items.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="payment_request",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_2(self, client: Kernel) -> None:
        item = client.vaults.items.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
                "line_items": [
                    {
                        "name": "name",
                        "description": "description",
                        "image_url": "image_url",
                        "product_url": "product_url",
                        "quantity": 1,
                        "sku": "sku",
                        "totals": [
                            {
                                "amount": 0,
                                "display_text": "display_text",
                                "type": "type",
                            }
                        ],
                        "unit_amount": 0,
                        "url": "url",
                    }
                ],
                "metadata": {"foo": "string"},
                "recurring": {
                    "interval": "day",
                    "interval_count": 1,
                },
                "totals": [
                    {
                        "amount": 0,
                        "display_text": "display_text",
                        "type": "type",
                    }
                ],
            },
            type="payment_request",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_2(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="payment_request",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_2(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="payment_request",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_2(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.update(
                key="x",
                id_or_name="",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
                type="payment_request",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.update(
                key="",
                id_or_name="id_or_name",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
                type="payment_request",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_3(self, client: Kernel) -> None:
        item = client.vaults.items.update(
            key="x",
            id_or_name="id_or_name",
            spec={},
            type="credential",
            version=1,
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_3(self, client: Kernel) -> None:
        item = client.vaults.items.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "add_fields": [
                    {
                        "name": "name",
                        "type": "text",
                        "label": "label",
                        "required": True,
                        "sensitive": True,
                    }
                ],
                "description": "description",
                "domain": "domain",
                "fields": {
                    "foo": {
                        "encrypted_value": "x",
                        "value": "value",
                    }
                },
                "remove_fields": ["x"],
            },
            type="credential",
            version=1,
            expected_item_id="x",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_3(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.update(
            key="x",
            id_or_name="id_or_name",
            spec={},
            type="credential",
            version=1,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_3(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.update(
            key="x",
            id_or_name="id_or_name",
            spec={},
            type="credential",
            version=1,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_3(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.update(
                key="x",
                id_or_name="",
                spec={},
                type="credential",
                version=1,
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.update(
                key="",
                id_or_name="id_or_name",
                spec={},
                type="credential",
                version=1,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Kernel) -> None:
        item = client.vaults.items.list(
            "id_or_name",
        )
        assert_matches_type(ItemListResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.list(
            "id_or_name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(ItemListResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.list(
            "id_or_name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(ItemListResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.list(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Kernel) -> None:
        item = client.vaults.items.delete(
            key="x",
            id_or_name="id_or_name",
        )
        assert item is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.delete(
            key="x",
            id_or_name="id_or_name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert item is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.delete(
            key="x",
            id_or_name="id_or_name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert item is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.delete(
                key="x",
                id_or_name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.delete(
                key="",
                id_or_name="id_or_name",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_events(self, client: Kernel) -> None:
        item = client.vaults.items.events(
            key="key",
            id_or_name="id_or_name",
        )
        assert_matches_type(ItemEventsResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_events_with_all_params(self, client: Kernel) -> None:
        item = client.vaults.items.events(
            key="key",
            id_or_name="id_or_name",
            after="after",
            include_deleted=True,
            wait=0,
        )
        assert_matches_type(ItemEventsResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_events(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.events(
            key="key",
            id_or_name="id_or_name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(ItemEventsResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_events(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.events(
            key="key",
            id_or_name="id_or_name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(ItemEventsResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_events(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.events(
                key="key",
                id_or_name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.events(
                key="",
                id_or_name="id_or_name",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_1(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="authorize",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_1(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="authorize",
            browser_id="x",
            page_url="https://example.com",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_1(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="authorize",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_1(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="authorize",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_1(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="authorize",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="authorize",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_2(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="restart_verification",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_2(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="restart_verification",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_2(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="restart_verification",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_2(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="restart_verification",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="restart_verification",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_3(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            amount=0,
            currency="SEW",
            occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="APPROVED",
            transaction_type="PURCHASE",
            type="confirm_transaction",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_3(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            amount=0,
            currency="SEW",
            occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="APPROVED",
            transaction_type="PURCHASE",
            type="confirm_transaction",
            failure_code="failure_code",
            order_id="x",
            order_url="https://example.com",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_3(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            amount=0,
            currency="SEW",
            occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="APPROVED",
            transaction_type="PURCHASE",
            type="confirm_transaction",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_3(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            amount=0,
            currency="SEW",
            occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="APPROVED",
            transaction_type="PURCHASE",
            type="confirm_transaction",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_3(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                amount=0,
                currency="SEW",
                occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
                status="APPROVED",
                transaction_type="PURCHASE",
                type="confirm_transaction",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                amount=0,
                currency="SEW",
                occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
                status="APPROVED",
                transaction_type="PURCHASE",
                type="confirm_transaction",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_4(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="collect",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_4(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="collect",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_4(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="collect",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_4(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="collect",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="collect",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_5(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            checkout={
                "browser_id": "browser_id",
                "environment": "production",
                "merchant_origin": "merchant_origin",
            },
            type="prepare_checkout",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_5(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            checkout={
                "browser_id": "browser_id",
                "environment": "production",
                "merchant_origin": "merchant_origin",
                "psp": "square",
            },
            type="prepare_checkout",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_5(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            checkout={
                "browser_id": "browser_id",
                "environment": "production",
                "merchant_origin": "merchant_origin",
            },
            type="prepare_checkout",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_5(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            checkout={
                "browser_id": "browser_id",
                "environment": "production",
                "merchant_origin": "merchant_origin",
            },
            type="prepare_checkout",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_5(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                checkout={
                    "browser_id": "browser_id",
                    "environment": "production",
                    "merchant_origin": "merchant_origin",
                },
                type="prepare_checkout",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                checkout={
                    "browser_id": "browser_id",
                    "environment": "production",
                    "merchant_origin": "merchant_origin",
                },
                type="prepare_checkout",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_6(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="fill",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_6(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="fill",
            fields=[
                {
                    "field": "number",
                    "selector": "#card-number",
                    "format": "MM/YY",
                },
                {
                    "field": "exp_month",
                    "selector": "#expiry-month",
                    "format": "MM/YY",
                },
                {
                    "field": "exp_year",
                    "selector": "#expiry-year",
                    "format": "MM/YY",
                },
                {
                    "field": "cvc",
                    "selector": "#security-code",
                    "format": "MM/YY",
                },
            ],
            page_url="https://shop.example/checkout",
            timeout_ms=1,
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_6(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="fill",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_6(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="fill",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_6(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                browser_id="browser-session-id",
                type="fill",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                browser_id="browser-session-id",
                type="fill",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_7(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="arm_passkey",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_7(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="arm_passkey",
            field="passkey",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_7(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="arm_passkey",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_7(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="arm_passkey",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_7(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                browser_id="browser-session-id",
                type="arm_passkey",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                browser_id="browser-session-id",
                type="arm_passkey",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_8(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="register_passkey",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_8(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="register_passkey",
            field="passkey",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_8(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="register_passkey",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_8(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="register_passkey",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_8(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                browser_id="browser-session-id",
                type="register_passkey",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                browser_id="browser-session-id",
                type="register_passkey",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_9(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="disarm_passkey",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_9(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="disarm_passkey",
            field="x",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_9(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="disarm_passkey",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_9(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="disarm_passkey",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_9(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                browser_id="browser-session-id",
                type="disarm_passkey",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                browser_id="browser-session-id",
                type="disarm_passkey",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_10(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_create_access_request",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_10(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_create_access_request",
            goal="goal",
            keywords=["x"],
            reason="reason",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_10(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_create_access_request",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_10(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_create_access_request",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_10(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="1pw_create_access_request",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="1pw_create_access_request",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_11(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_access_request_status",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_11(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_access_request_status",
            timeout_seconds=0,
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_11(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_access_request_status",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_11(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_access_request_status",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_11(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="1pw_access_request_status",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="1pw_access_request_status",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_12(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="x",
            page_url="https://example.com",
            type="1pw_fill",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_12(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="x",
            page_url="https://example.com",
            type="1pw_fill",
            entry_id="x",
            target_id="x",
            timeout_ms=1,
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_12(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="x",
            page_url="https://example.com",
            type="1pw_fill",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_12(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="x",
            page_url="https://example.com",
            type="1pw_fill",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_12(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                browser_id="x",
                page_url="https://example.com",
                type="1pw_fill",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                browser_id="x",
                page_url="https://example.com",
                type="1pw_fill",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_13(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_recover",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_13(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_recover",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_13(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_recover",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_13(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="1pw_recover",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="1pw_recover",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_14(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_disconnect",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_14(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_disconnect",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_14(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_disconnect",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_14(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="1pw_disconnect",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="1pw_disconnect",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_15(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="1pw_update_access_token",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_15(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="1pw_update_access_token",
            access_token_expires_at=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_15(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="1pw_update_access_token",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_15(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="1pw_update_access_token",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_15(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                access_token="x",
                type="1pw_update_access_token",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                access_token="x",
                type="1pw_update_access_token",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_16(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="update_access_token",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_16(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="update_access_token",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_16(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="update_access_token",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_16(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                access_token="x",
                type="update_access_token",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                access_token="x",
                type="update_access_token",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_17(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            bindings=[
                {
                    "field": "email",
                    "input_path": "/email",
                },
                {
                    "field": "password",
                    "input_path": "/password",
                },
            ],
            browser_id="browser-session-id",
            input={
                "email": "bar",
                "password": "bar",
            },
            page_url="https://accounts.example.com/signin",
            tool_ref="opaque-live-tool-ref",
            type="webmcp_invoke",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_17(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            bindings=[
                {
                    "field": "email",
                    "input_path": "/email",
                    "format": "format",
                },
                {
                    "field": "password",
                    "input_path": "/password",
                    "format": "format",
                },
            ],
            browser_id="browser-session-id",
            input={
                "email": "bar",
                "password": "bar",
            },
            page_url="https://accounts.example.com/signin",
            tool_ref="opaque-live-tool-ref",
            type="webmcp_invoke",
            timeout_sec=1,
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_17(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            bindings=[
                {
                    "field": "email",
                    "input_path": "/email",
                },
                {
                    "field": "password",
                    "input_path": "/password",
                },
            ],
            browser_id="browser-session-id",
            input={
                "email": "bar",
                "password": "bar",
            },
            page_url="https://accounts.example.com/signin",
            tool_ref="opaque-live-tool-ref",
            type="webmcp_invoke",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_17(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            bindings=[
                {
                    "field": "email",
                    "input_path": "/email",
                },
                {
                    "field": "password",
                    "input_path": "/password",
                },
            ],
            browser_id="browser-session-id",
            input={
                "email": "bar",
                "password": "bar",
            },
            page_url="https://accounts.example.com/signin",
            tool_ref="opaque-live-tool-ref",
            type="webmcp_invoke",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_17(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                bindings=[
                    {
                        "field": "email",
                        "input_path": "/email",
                    },
                    {
                        "field": "password",
                        "input_path": "/password",
                    },
                ],
                browser_id="browser-session-id",
                input={
                    "email": "bar",
                    "password": "bar",
                },
                page_url="https://accounts.example.com/signin",
                tool_ref="opaque-live-tool-ref",
                type="webmcp_invoke",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                bindings=[
                    {
                        "field": "email",
                        "input_path": "/email",
                    },
                    {
                        "field": "password",
                        "input_path": "/password",
                    },
                ],
                browser_id="browser-session-id",
                input={
                    "email": "bar",
                    "password": "bar",
                },
                page_url="https://accounts.example.com/signin",
                tool_ref="opaque-live-tool-ref",
                type="webmcp_invoke",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_18(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="add_payment_method",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_18(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="add_payment_method",
            enrollment="hosted",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_18(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="add_payment_method",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_18(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="add_payment_method",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_18(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="add_payment_method",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="add_payment_method",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_19(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            payment_method_id="x",
            type="remove_payment_method",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_19(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            payment_method_id="x",
            type="remove_payment_method",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_19(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            payment_method_id="x",
            type="remove_payment_method",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_19(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                payment_method_id="x",
                type="remove_payment_method",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                payment_method_id="x",
                type="remove_payment_method",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_overload_20(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="link_balance_setup",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_perform_operation_with_all_params_overload_20(self, client: Kernel) -> None:
        item = client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="link_balance_setup",
            desired_balance_amount=100,
            desired_transaction_limit=100,
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_perform_operation_overload_20(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="link_balance_setup",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_perform_operation_overload_20(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="link_balance_setup",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_perform_operation_overload_20(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="link_balance_setup",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="link_balance_setup",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_overload_1(self, client: Kernel) -> None:
        item = client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "link",
            },
            type="wallet",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_with_all_params_overload_1(self, client: Kernel) -> None:
        item = client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "link",
            },
            type="wallet",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_upsert_overload_1(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "link",
            },
            type="wallet",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_upsert_overload_1(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "link",
            },
            type="wallet",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_upsert_overload_1(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.upsert(
                key="x",
                id_or_name="",
                spec={
                    "authorization": {
                        "client": {"type": "kernel_managed"},
                        "method": "oauth",
                    },
                    "provider": "link",
                },
                type="wallet",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.upsert(
                key="",
                id_or_name="id_or_name",
                spec={
                    "authorization": {
                        "client": {"type": "kernel_managed"},
                        "method": "oauth",
                    },
                    "provider": "link",
                },
                type="wallet",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_overload_2(self, client: Kernel) -> None:
        item = client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="card",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_with_all_params_overload_2(self, client: Kernel) -> None:
        item = client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
                "line_items": [
                    {
                        "name": "name",
                        "description": "description",
                        "image_url": "image_url",
                        "product_url": "product_url",
                        "quantity": 1,
                        "sku": "sku",
                        "totals": [
                            {
                                "amount": 0,
                                "display_text": "display_text",
                                "type": "type",
                            }
                        ],
                        "unit_amount": 0,
                        "url": "url",
                    }
                ],
                "metadata": {"foo": "string"},
                "recurring": {
                    "interval": "day",
                    "interval_count": 1,
                },
                "totals": [
                    {
                        "amount": 0,
                        "display_text": "display_text",
                        "type": "type",
                    }
                ],
            },
            type="card",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_upsert_overload_2(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="card",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_upsert_overload_2(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="card",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_upsert_overload_2(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.upsert(
                key="x",
                id_or_name="",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
                type="card",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.upsert(
                key="",
                id_or_name="id_or_name",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
                type="card",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_overload_3(self, client: Kernel) -> None:
        item = client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="payment_request",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_with_all_params_overload_3(self, client: Kernel) -> None:
        item = client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
                "line_items": [
                    {
                        "name": "name",
                        "description": "description",
                        "image_url": "image_url",
                        "product_url": "product_url",
                        "quantity": 1,
                        "sku": "sku",
                        "totals": [
                            {
                                "amount": 0,
                                "display_text": "display_text",
                                "type": "type",
                            }
                        ],
                        "unit_amount": 0,
                        "url": "url",
                    }
                ],
                "metadata": {"foo": "string"},
                "recurring": {
                    "interval": "day",
                    "interval_count": 1,
                },
                "totals": [
                    {
                        "amount": 0,
                        "display_text": "display_text",
                        "type": "type",
                    }
                ],
            },
            type="payment_request",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_upsert_overload_3(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="payment_request",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_upsert_overload_3(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="payment_request",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_upsert_overload_3(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.upsert(
                key="x",
                id_or_name="",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
                type="payment_request",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.upsert(
                key="",
                id_or_name="id_or_name",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
                type="payment_request",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_overload_4(self, client: Kernel) -> None:
        item = client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "1password",
            },
            type="credential_account",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_upsert_overload_4(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "1password",
            },
            type="credential_account",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_upsert_overload_4(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "1password",
            },
            type="credential_account",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_upsert_overload_4(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.upsert(
                key="x",
                id_or_name="",
                spec={
                    "authorization": {
                        "client": {"type": "kernel_managed"},
                        "method": "oauth",
                    },
                    "provider": "1password",
                },
                type="credential_account",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.upsert(
                key="",
                id_or_name="id_or_name",
                spec={
                    "authorization": {
                        "client": {"type": "kernel_managed"},
                        "method": "oauth",
                    },
                    "provider": "1password",
                },
                type="credential_account",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_overload_5(self, client: Kernel) -> None:
        item = client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "fields": [
                    {
                        "name": "name",
                        "type": "text",
                    }
                ],
                "provider": "kernel",
            },
            type="credential",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_with_all_params_overload_5(self, client: Kernel) -> None:
        item = client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "fields": [
                    {
                        "name": "name",
                        "type": "text",
                        "encrypted_value": "x",
                        "label": "label",
                        "required": True,
                        "sensitive": True,
                        "value": "x",
                    }
                ],
                "provider": "kernel",
                "description": "description",
                "domain": "domain",
            },
            type="credential",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_upsert_overload_5(self, client: Kernel) -> None:
        response = client.vaults.items.with_raw_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "fields": [
                    {
                        "name": "name",
                        "type": "text",
                    }
                ],
                "provider": "kernel",
            },
            type="credential",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_upsert_overload_5(self, client: Kernel) -> None:
        with client.vaults.items.with_streaming_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "fields": [
                    {
                        "name": "name",
                        "type": "text",
                    }
                ],
                "provider": "kernel",
            },
            type="credential",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_upsert_overload_5(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            client.vaults.items.with_raw_response.upsert(
                key="x",
                id_or_name="",
                spec={
                    "fields": [
                        {
                            "name": "name",
                            "type": "text",
                        }
                    ],
                    "provider": "kernel",
                },
                type="credential",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            client.vaults.items.with_raw_response.upsert(
                key="",
                id_or_name="id_or_name",
                spec={
                    "fields": [
                        {
                            "name": "name",
                            "type": "text",
                        }
                    ],
                    "provider": "kernel",
                },
                type="credential",
            )


class TestAsyncItems:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.retrieve(
            key="x",
            id_or_name="id_or_name",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.retrieve(
            key="x",
            id_or_name="id_or_name",
            expand=["payment_methods"],
            wait=0,
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.retrieve(
            key="x",
            id_or_name="id_or_name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.retrieve(
            key="x",
            id_or_name="id_or_name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.retrieve(
                key="x",
                id_or_name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.retrieve(
                key="",
                id_or_name="id_or_name",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_1(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_1(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
                "line_items": [
                    {
                        "name": "name",
                        "description": "description",
                        "image_url": "image_url",
                        "product_url": "product_url",
                        "quantity": 1,
                        "sku": "sku",
                        "totals": [
                            {
                                "amount": 0,
                                "display_text": "display_text",
                                "type": "type",
                            }
                        ],
                        "unit_amount": 0,
                        "url": "url",
                    }
                ],
                "metadata": {"foo": "string"},
                "recurring": {
                    "interval": "day",
                    "interval_count": 1,
                },
                "totals": [
                    {
                        "amount": 0,
                        "display_text": "display_text",
                        "type": "type",
                    }
                ],
            },
            type="card",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_1(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_1(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_1(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.update(
                key="x",
                id_or_name="",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.update(
                key="",
                id_or_name="id_or_name",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_2(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="payment_request",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_2(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
                "line_items": [
                    {
                        "name": "name",
                        "description": "description",
                        "image_url": "image_url",
                        "product_url": "product_url",
                        "quantity": 1,
                        "sku": "sku",
                        "totals": [
                            {
                                "amount": 0,
                                "display_text": "display_text",
                                "type": "type",
                            }
                        ],
                        "unit_amount": 0,
                        "url": "url",
                    }
                ],
                "metadata": {"foo": "string"},
                "recurring": {
                    "interval": "day",
                    "interval_count": 1,
                },
                "totals": [
                    {
                        "amount": 0,
                        "display_text": "display_text",
                        "type": "type",
                    }
                ],
            },
            type="payment_request",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_2(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="payment_request",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_2(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="payment_request",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_2(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.update(
                key="x",
                id_or_name="",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
                type="payment_request",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.update(
                key="",
                id_or_name="id_or_name",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
                type="payment_request",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_3(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.update(
            key="x",
            id_or_name="id_or_name",
            spec={},
            type="credential",
            version=1,
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_3(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.update(
            key="x",
            id_or_name="id_or_name",
            spec={
                "add_fields": [
                    {
                        "name": "name",
                        "type": "text",
                        "label": "label",
                        "required": True,
                        "sensitive": True,
                    }
                ],
                "description": "description",
                "domain": "domain",
                "fields": {
                    "foo": {
                        "encrypted_value": "x",
                        "value": "value",
                    }
                },
                "remove_fields": ["x"],
            },
            type="credential",
            version=1,
            expected_item_id="x",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_3(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.update(
            key="x",
            id_or_name="id_or_name",
            spec={},
            type="credential",
            version=1,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_3(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.update(
            key="x",
            id_or_name="id_or_name",
            spec={},
            type="credential",
            version=1,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_3(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.update(
                key="x",
                id_or_name="",
                spec={},
                type="credential",
                version=1,
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.update(
                key="",
                id_or_name="id_or_name",
                spec={},
                type="credential",
                version=1,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.list(
            "id_or_name",
        )
        assert_matches_type(ItemListResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.list(
            "id_or_name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(ItemListResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.list(
            "id_or_name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(ItemListResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.list(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.delete(
            key="x",
            id_or_name="id_or_name",
        )
        assert item is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.delete(
            key="x",
            id_or_name="id_or_name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert item is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.delete(
            key="x",
            id_or_name="id_or_name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert item is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.delete(
                key="x",
                id_or_name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.delete(
                key="",
                id_or_name="id_or_name",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_events(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.events(
            key="key",
            id_or_name="id_or_name",
        )
        assert_matches_type(ItemEventsResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_events_with_all_params(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.events(
            key="key",
            id_or_name="id_or_name",
            after="after",
            include_deleted=True,
            wait=0,
        )
        assert_matches_type(ItemEventsResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_events(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.events(
            key="key",
            id_or_name="id_or_name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(ItemEventsResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_events(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.events(
            key="key",
            id_or_name="id_or_name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(ItemEventsResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_events(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.events(
                key="key",
                id_or_name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.events(
                key="",
                id_or_name="id_or_name",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_1(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="authorize",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_1(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="authorize",
            browser_id="x",
            page_url="https://example.com",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_1(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="authorize",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_1(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="authorize",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_1(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="authorize",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="authorize",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_2(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="restart_verification",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_2(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="restart_verification",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_2(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="restart_verification",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_2(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="restart_verification",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="restart_verification",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_3(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            amount=0,
            currency="SEW",
            occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="APPROVED",
            transaction_type="PURCHASE",
            type="confirm_transaction",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_3(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            amount=0,
            currency="SEW",
            occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="APPROVED",
            transaction_type="PURCHASE",
            type="confirm_transaction",
            failure_code="failure_code",
            order_id="x",
            order_url="https://example.com",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_3(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            amount=0,
            currency="SEW",
            occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="APPROVED",
            transaction_type="PURCHASE",
            type="confirm_transaction",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_3(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            amount=0,
            currency="SEW",
            occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="APPROVED",
            transaction_type="PURCHASE",
            type="confirm_transaction",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_3(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                amount=0,
                currency="SEW",
                occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
                status="APPROVED",
                transaction_type="PURCHASE",
                type="confirm_transaction",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                amount=0,
                currency="SEW",
                occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
                status="APPROVED",
                transaction_type="PURCHASE",
                type="confirm_transaction",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_4(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="collect",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_4(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="collect",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_4(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="collect",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_4(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="collect",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="collect",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_5(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            checkout={
                "browser_id": "browser_id",
                "environment": "production",
                "merchant_origin": "merchant_origin",
            },
            type="prepare_checkout",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_5(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            checkout={
                "browser_id": "browser_id",
                "environment": "production",
                "merchant_origin": "merchant_origin",
                "psp": "square",
            },
            type="prepare_checkout",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_5(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            checkout={
                "browser_id": "browser_id",
                "environment": "production",
                "merchant_origin": "merchant_origin",
            },
            type="prepare_checkout",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_5(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            checkout={
                "browser_id": "browser_id",
                "environment": "production",
                "merchant_origin": "merchant_origin",
            },
            type="prepare_checkout",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_5(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                checkout={
                    "browser_id": "browser_id",
                    "environment": "production",
                    "merchant_origin": "merchant_origin",
                },
                type="prepare_checkout",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                checkout={
                    "browser_id": "browser_id",
                    "environment": "production",
                    "merchant_origin": "merchant_origin",
                },
                type="prepare_checkout",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_6(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="fill",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_6(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="fill",
            fields=[
                {
                    "field": "number",
                    "selector": "#card-number",
                    "format": "MM/YY",
                },
                {
                    "field": "exp_month",
                    "selector": "#expiry-month",
                    "format": "MM/YY",
                },
                {
                    "field": "exp_year",
                    "selector": "#expiry-year",
                    "format": "MM/YY",
                },
                {
                    "field": "cvc",
                    "selector": "#security-code",
                    "format": "MM/YY",
                },
            ],
            page_url="https://shop.example/checkout",
            timeout_ms=1,
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_6(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="fill",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_6(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="fill",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_6(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                browser_id="browser-session-id",
                type="fill",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                browser_id="browser-session-id",
                type="fill",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_7(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="arm_passkey",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_7(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="arm_passkey",
            field="passkey",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_7(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="arm_passkey",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_7(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="arm_passkey",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_7(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                browser_id="browser-session-id",
                type="arm_passkey",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                browser_id="browser-session-id",
                type="arm_passkey",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_8(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="register_passkey",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_8(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="register_passkey",
            field="passkey",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_8(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="register_passkey",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_8(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="register_passkey",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_8(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                browser_id="browser-session-id",
                type="register_passkey",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                browser_id="browser-session-id",
                type="register_passkey",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_9(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="disarm_passkey",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_9(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="disarm_passkey",
            field="x",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_9(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="disarm_passkey",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_9(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="browser-session-id",
            type="disarm_passkey",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_9(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                browser_id="browser-session-id",
                type="disarm_passkey",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                browser_id="browser-session-id",
                type="disarm_passkey",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_10(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_create_access_request",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_10(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_create_access_request",
            goal="goal",
            keywords=["x"],
            reason="reason",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_10(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_create_access_request",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_10(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_create_access_request",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_10(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="1pw_create_access_request",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="1pw_create_access_request",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_11(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_access_request_status",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_11(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_access_request_status",
            timeout_seconds=0,
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_11(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_access_request_status",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_11(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_access_request_status",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_11(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="1pw_access_request_status",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="1pw_access_request_status",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_12(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="x",
            page_url="https://example.com",
            type="1pw_fill",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_12(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="x",
            page_url="https://example.com",
            type="1pw_fill",
            entry_id="x",
            target_id="x",
            timeout_ms=1,
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_12(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="x",
            page_url="https://example.com",
            type="1pw_fill",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_12(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            browser_id="x",
            page_url="https://example.com",
            type="1pw_fill",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_12(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                browser_id="x",
                page_url="https://example.com",
                type="1pw_fill",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                browser_id="x",
                page_url="https://example.com",
                type="1pw_fill",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_13(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_recover",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_13(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_recover",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_13(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_recover",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_13(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="1pw_recover",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="1pw_recover",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_14(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_disconnect",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_14(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_disconnect",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_14(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="1pw_disconnect",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_14(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="1pw_disconnect",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="1pw_disconnect",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_15(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="1pw_update_access_token",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_15(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="1pw_update_access_token",
            access_token_expires_at=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_15(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="1pw_update_access_token",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_15(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="1pw_update_access_token",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_15(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                access_token="x",
                type="1pw_update_access_token",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                access_token="x",
                type="1pw_update_access_token",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_16(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="update_access_token",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_16(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="update_access_token",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_16(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            access_token="x",
            type="update_access_token",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_16(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                access_token="x",
                type="update_access_token",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                access_token="x",
                type="update_access_token",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_17(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            bindings=[
                {
                    "field": "email",
                    "input_path": "/email",
                },
                {
                    "field": "password",
                    "input_path": "/password",
                },
            ],
            browser_id="browser-session-id",
            input={
                "email": "bar",
                "password": "bar",
            },
            page_url="https://accounts.example.com/signin",
            tool_ref="opaque-live-tool-ref",
            type="webmcp_invoke",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_17(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            bindings=[
                {
                    "field": "email",
                    "input_path": "/email",
                    "format": "format",
                },
                {
                    "field": "password",
                    "input_path": "/password",
                    "format": "format",
                },
            ],
            browser_id="browser-session-id",
            input={
                "email": "bar",
                "password": "bar",
            },
            page_url="https://accounts.example.com/signin",
            tool_ref="opaque-live-tool-ref",
            type="webmcp_invoke",
            timeout_sec=1,
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_17(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            bindings=[
                {
                    "field": "email",
                    "input_path": "/email",
                },
                {
                    "field": "password",
                    "input_path": "/password",
                },
            ],
            browser_id="browser-session-id",
            input={
                "email": "bar",
                "password": "bar",
            },
            page_url="https://accounts.example.com/signin",
            tool_ref="opaque-live-tool-ref",
            type="webmcp_invoke",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_17(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            bindings=[
                {
                    "field": "email",
                    "input_path": "/email",
                },
                {
                    "field": "password",
                    "input_path": "/password",
                },
            ],
            browser_id="browser-session-id",
            input={
                "email": "bar",
                "password": "bar",
            },
            page_url="https://accounts.example.com/signin",
            tool_ref="opaque-live-tool-ref",
            type="webmcp_invoke",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_17(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                bindings=[
                    {
                        "field": "email",
                        "input_path": "/email",
                    },
                    {
                        "field": "password",
                        "input_path": "/password",
                    },
                ],
                browser_id="browser-session-id",
                input={
                    "email": "bar",
                    "password": "bar",
                },
                page_url="https://accounts.example.com/signin",
                tool_ref="opaque-live-tool-ref",
                type="webmcp_invoke",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                bindings=[
                    {
                        "field": "email",
                        "input_path": "/email",
                    },
                    {
                        "field": "password",
                        "input_path": "/password",
                    },
                ],
                browser_id="browser-session-id",
                input={
                    "email": "bar",
                    "password": "bar",
                },
                page_url="https://accounts.example.com/signin",
                tool_ref="opaque-live-tool-ref",
                type="webmcp_invoke",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_18(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="add_payment_method",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_18(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="add_payment_method",
            enrollment="hosted",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_18(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="add_payment_method",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_18(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="add_payment_method",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_18(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="add_payment_method",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="add_payment_method",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_19(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            payment_method_id="x",
            type="remove_payment_method",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_19(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            payment_method_id="x",
            type="remove_payment_method",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_19(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            payment_method_id="x",
            type="remove_payment_method",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_19(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                payment_method_id="x",
                type="remove_payment_method",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                payment_method_id="x",
                type="remove_payment_method",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_overload_20(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="link_balance_setup",
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_perform_operation_with_all_params_overload_20(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="link_balance_setup",
            desired_balance_amount=100,
            desired_transaction_limit=100,
        )
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_perform_operation_overload_20(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="link_balance_setup",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItemOperationResponse, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_perform_operation_overload_20(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.perform_operation(
            key="key",
            id_or_name="id_or_name",
            type="link_balance_setup",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItemOperationResponse, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_perform_operation_overload_20(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="key",
                id_or_name="",
                type="link_balance_setup",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.perform_operation(
                key="",
                id_or_name="id_or_name",
                type="link_balance_setup",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_overload_1(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "link",
            },
            type="wallet",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_with_all_params_overload_1(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "link",
            },
            type="wallet",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_upsert_overload_1(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "link",
            },
            type="wallet",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_upsert_overload_1(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "link",
            },
            type="wallet",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_upsert_overload_1(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.upsert(
                key="x",
                id_or_name="",
                spec={
                    "authorization": {
                        "client": {"type": "kernel_managed"},
                        "method": "oauth",
                    },
                    "provider": "link",
                },
                type="wallet",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.upsert(
                key="",
                id_or_name="id_or_name",
                spec={
                    "authorization": {
                        "client": {"type": "kernel_managed"},
                        "method": "oauth",
                    },
                    "provider": "link",
                },
                type="wallet",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_overload_2(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="card",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_with_all_params_overload_2(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
                "line_items": [
                    {
                        "name": "name",
                        "description": "description",
                        "image_url": "image_url",
                        "product_url": "product_url",
                        "quantity": 1,
                        "sku": "sku",
                        "totals": [
                            {
                                "amount": 0,
                                "display_text": "display_text",
                                "type": "type",
                            }
                        ],
                        "unit_amount": 0,
                        "url": "url",
                    }
                ],
                "metadata": {"foo": "string"},
                "recurring": {
                    "interval": "day",
                    "interval_count": 1,
                },
                "totals": [
                    {
                        "amount": 0,
                        "display_text": "display_text",
                        "type": "type",
                    }
                ],
            },
            type="card",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_upsert_overload_2(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="card",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_upsert_overload_2(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="card",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_upsert_overload_2(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.upsert(
                key="x",
                id_or_name="",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
                type="card",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.upsert(
                key="",
                id_or_name="id_or_name",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
                type="card",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_overload_3(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="payment_request",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_with_all_params_overload_3(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
                "line_items": [
                    {
                        "name": "name",
                        "description": "description",
                        "image_url": "image_url",
                        "product_url": "product_url",
                        "quantity": 1,
                        "sku": "sku",
                        "totals": [
                            {
                                "amount": 0,
                                "display_text": "display_text",
                                "type": "type",
                            }
                        ],
                        "unit_amount": 0,
                        "url": "url",
                    }
                ],
                "metadata": {"foo": "string"},
                "recurring": {
                    "interval": "day",
                    "interval_count": 1,
                },
                "totals": [
                    {
                        "amount": 0,
                        "display_text": "display_text",
                        "type": "type",
                    }
                ],
            },
            type="payment_request",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_upsert_overload_3(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="payment_request",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_upsert_overload_3(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "amount": 1,
                "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                "currency": "bFx",
                "merchant_name": "x",
                "merchant_url": "https://example.com",
                "payment_method_id": "x",
                "provider": "link",
                "wallet": "wallet",
            },
            type="payment_request",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_upsert_overload_3(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.upsert(
                key="x",
                id_or_name="",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
                type="payment_request",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.upsert(
                key="",
                id_or_name="id_or_name",
                spec={
                    "amount": 1,
                    "context": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "currency": "bFx",
                    "merchant_name": "x",
                    "merchant_url": "https://example.com",
                    "payment_method_id": "x",
                    "provider": "link",
                    "wallet": "wallet",
                },
                type="payment_request",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_overload_4(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "1password",
            },
            type="credential_account",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_upsert_overload_4(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "1password",
            },
            type="credential_account",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_upsert_overload_4(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "authorization": {
                    "client": {"type": "kernel_managed"},
                    "method": "oauth",
                },
                "provider": "1password",
            },
            type="credential_account",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_upsert_overload_4(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.upsert(
                key="x",
                id_or_name="",
                spec={
                    "authorization": {
                        "client": {"type": "kernel_managed"},
                        "method": "oauth",
                    },
                    "provider": "1password",
                },
                type="credential_account",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.upsert(
                key="",
                id_or_name="id_or_name",
                spec={
                    "authorization": {
                        "client": {"type": "kernel_managed"},
                        "method": "oauth",
                    },
                    "provider": "1password",
                },
                type="credential_account",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_overload_5(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "fields": [
                    {
                        "name": "name",
                        "type": "text",
                    }
                ],
                "provider": "kernel",
            },
            type="credential",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_with_all_params_overload_5(self, async_client: AsyncKernel) -> None:
        item = await async_client.vaults.items.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "fields": [
                    {
                        "name": "name",
                        "type": "text",
                        "encrypted_value": "x",
                        "label": "label",
                        "required": True,
                        "sensitive": True,
                        "value": "x",
                    }
                ],
                "provider": "kernel",
                "description": "description",
                "domain": "domain",
            },
            type="credential",
        )
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_upsert_overload_5(self, async_client: AsyncKernel) -> None:
        response = await async_client.vaults.items.with_raw_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "fields": [
                    {
                        "name": "name",
                        "type": "text",
                    }
                ],
                "provider": "kernel",
            },
            type="credential",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        item = await response.parse()
        assert_matches_type(VaultItem, item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_upsert_overload_5(self, async_client: AsyncKernel) -> None:
        async with async_client.vaults.items.with_streaming_response.upsert(
            key="x",
            id_or_name="id_or_name",
            spec={
                "fields": [
                    {
                        "name": "name",
                        "type": "text",
                    }
                ],
                "provider": "kernel",
            },
            type="credential",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            item = await response.parse()
            assert_matches_type(VaultItem, item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_upsert_overload_5(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_name` but received ''"):
            await async_client.vaults.items.with_raw_response.upsert(
                key="x",
                id_or_name="",
                spec={
                    "fields": [
                        {
                            "name": "name",
                            "type": "text",
                        }
                    ],
                    "provider": "kernel",
                },
                type="credential",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `key` but received ''"):
            await async_client.vaults.items.with_raw_response.upsert(
                key="",
                id_or_name="id_or_name",
                spec={
                    "fields": [
                        {
                            "name": "name",
                            "type": "text",
                        }
                    ],
                    "provider": "kernel",
                },
                type="credential",
            )
