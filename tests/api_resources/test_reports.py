# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from kernel import Kernel, AsyncKernel
from tests.utils import assert_matches_type
from kernel.types import Report, ReportQueryResponse
from kernel._utils import parse_datetime
from kernel.pagination import SyncOffsetPagination, AsyncOffsetPagination

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestReports:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Kernel) -> None:
        report = client.reports.create(
            data={
                "result": "bar",
                "evidence": "bar",
            },
            task_id="x",
            type="task.result",
        )
        assert_matches_type(Report, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Kernel) -> None:
        report = client.reports.create(
            data={
                "result": "bar",
                "evidence": "bar",
            },
            task_id="x",
            type="task.result",
            occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            schema_version=1,
            session_id="x",
        )
        assert_matches_type(Report, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Kernel) -> None:
        response = client.reports.with_raw_response.create(
            data={
                "result": "bar",
                "evidence": "bar",
            },
            task_id="x",
            type="task.result",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        report = response.parse()
        assert_matches_type(Report, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Kernel) -> None:
        with client.reports.with_streaming_response.create(
            data={
                "result": "bar",
                "evidence": "bar",
            },
            task_id="x",
            type="task.result",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            report = response.parse()
            assert_matches_type(Report, report, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Kernel) -> None:
        report = client.reports.retrieve(
            "id",
        )
        assert_matches_type(Report, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Kernel) -> None:
        response = client.reports.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        report = response.parse()
        assert_matches_type(Report, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Kernel) -> None:
        with client.reports.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            report = response.parse()
            assert_matches_type(Report, report, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Kernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.reports.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Kernel) -> None:
        report = client.reports.list(
            task_id="task_id",
        )
        assert_matches_type(SyncOffsetPagination[Report], report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Kernel) -> None:
        report = client.reports.list(
            task_id="task_id",
            limit=1,
            offset=0,
            type="type",
        )
        assert_matches_type(SyncOffsetPagination[Report], report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Kernel) -> None:
        response = client.reports.with_raw_response.list(
            task_id="task_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        report = response.parse()
        assert_matches_type(SyncOffsetPagination[Report], report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Kernel) -> None:
        with client.reports.with_streaming_response.list(
            task_id="task_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            report = response.parse()
            assert_matches_type(SyncOffsetPagination[Report], report, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_query(self, client: Kernel) -> None:
        report = client.reports.query(
            aggregate={"operation": "count"},
            group_by=["data.symptom"],
            occurred_after=parse_datetime("2019-12-27T18:11:19.117Z"),
            occurred_before=parse_datetime("2019-12-27T18:11:19.117Z"),
            type="bot_detection.observation",
        )
        assert_matches_type(ReportQueryResponse, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_query_with_all_params(self, client: Kernel) -> None:
        report = client.reports.query(
            aggregate={
                "operation": "count",
                "field": "field",
            },
            group_by=["data.symptom"],
            occurred_after=parse_datetime("2019-12-27T18:11:19.117Z"),
            occurred_before=parse_datetime("2019-12-27T18:11:19.117Z"),
            type="bot_detection.observation",
            filters={"foo": "string"},
            limit=1,
            schema_version=1,
            task_filter={
                "browser_ids": ["x"],
                "metadata": {"foo": "string"},
                "started_after": parse_datetime("2019-12-27T18:11:19.117Z"),
                "started_before": parse_datetime("2019-12-27T18:11:19.117Z"),
            },
        )
        assert_matches_type(ReportQueryResponse, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_query(self, client: Kernel) -> None:
        response = client.reports.with_raw_response.query(
            aggregate={"operation": "count"},
            group_by=["data.symptom"],
            occurred_after=parse_datetime("2019-12-27T18:11:19.117Z"),
            occurred_before=parse_datetime("2019-12-27T18:11:19.117Z"),
            type="bot_detection.observation",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        report = response.parse()
        assert_matches_type(ReportQueryResponse, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_query(self, client: Kernel) -> None:
        with client.reports.with_streaming_response.query(
            aggregate={"operation": "count"},
            group_by=["data.symptom"],
            occurred_after=parse_datetime("2019-12-27T18:11:19.117Z"),
            occurred_before=parse_datetime("2019-12-27T18:11:19.117Z"),
            type="bot_detection.observation",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            report = response.parse()
            assert_matches_type(ReportQueryResponse, report, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncReports:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncKernel) -> None:
        report = await async_client.reports.create(
            data={
                "result": "bar",
                "evidence": "bar",
            },
            task_id="x",
            type="task.result",
        )
        assert_matches_type(Report, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncKernel) -> None:
        report = await async_client.reports.create(
            data={
                "result": "bar",
                "evidence": "bar",
            },
            task_id="x",
            type="task.result",
            occurred_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            schema_version=1,
            session_id="x",
        )
        assert_matches_type(Report, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncKernel) -> None:
        response = await async_client.reports.with_raw_response.create(
            data={
                "result": "bar",
                "evidence": "bar",
            },
            task_id="x",
            type="task.result",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        report = await response.parse()
        assert_matches_type(Report, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncKernel) -> None:
        async with async_client.reports.with_streaming_response.create(
            data={
                "result": "bar",
                "evidence": "bar",
            },
            task_id="x",
            type="task.result",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            report = await response.parse()
            assert_matches_type(Report, report, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKernel) -> None:
        report = await async_client.reports.retrieve(
            "id",
        )
        assert_matches_type(Report, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKernel) -> None:
        response = await async_client.reports.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        report = await response.parse()
        assert_matches_type(Report, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKernel) -> None:
        async with async_client.reports.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            report = await response.parse()
            assert_matches_type(Report, report, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKernel) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.reports.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKernel) -> None:
        report = await async_client.reports.list(
            task_id="task_id",
        )
        assert_matches_type(AsyncOffsetPagination[Report], report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKernel) -> None:
        report = await async_client.reports.list(
            task_id="task_id",
            limit=1,
            offset=0,
            type="type",
        )
        assert_matches_type(AsyncOffsetPagination[Report], report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKernel) -> None:
        response = await async_client.reports.with_raw_response.list(
            task_id="task_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        report = await response.parse()
        assert_matches_type(AsyncOffsetPagination[Report], report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKernel) -> None:
        async with async_client.reports.with_streaming_response.list(
            task_id="task_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            report = await response.parse()
            assert_matches_type(AsyncOffsetPagination[Report], report, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_query(self, async_client: AsyncKernel) -> None:
        report = await async_client.reports.query(
            aggregate={"operation": "count"},
            group_by=["data.symptom"],
            occurred_after=parse_datetime("2019-12-27T18:11:19.117Z"),
            occurred_before=parse_datetime("2019-12-27T18:11:19.117Z"),
            type="bot_detection.observation",
        )
        assert_matches_type(ReportQueryResponse, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_query_with_all_params(self, async_client: AsyncKernel) -> None:
        report = await async_client.reports.query(
            aggregate={
                "operation": "count",
                "field": "field",
            },
            group_by=["data.symptom"],
            occurred_after=parse_datetime("2019-12-27T18:11:19.117Z"),
            occurred_before=parse_datetime("2019-12-27T18:11:19.117Z"),
            type="bot_detection.observation",
            filters={"foo": "string"},
            limit=1,
            schema_version=1,
            task_filter={
                "browser_ids": ["x"],
                "metadata": {"foo": "string"},
                "started_after": parse_datetime("2019-12-27T18:11:19.117Z"),
                "started_before": parse_datetime("2019-12-27T18:11:19.117Z"),
            },
        )
        assert_matches_type(ReportQueryResponse, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_query(self, async_client: AsyncKernel) -> None:
        response = await async_client.reports.with_raw_response.query(
            aggregate={"operation": "count"},
            group_by=["data.symptom"],
            occurred_after=parse_datetime("2019-12-27T18:11:19.117Z"),
            occurred_before=parse_datetime("2019-12-27T18:11:19.117Z"),
            type="bot_detection.observation",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        report = await response.parse()
        assert_matches_type(ReportQueryResponse, report, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_query(self, async_client: AsyncKernel) -> None:
        async with async_client.reports.with_streaming_response.query(
            aggregate={"operation": "count"},
            group_by=["data.symptom"],
            occurred_after=parse_datetime("2019-12-27T18:11:19.117Z"),
            occurred_before=parse_datetime("2019-12-27T18:11:19.117Z"),
            type="bot_detection.observation",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            report = await response.parse()
            assert_matches_type(ReportQueryResponse, report, path=["response"])

        assert cast(Any, response.is_closed) is True
