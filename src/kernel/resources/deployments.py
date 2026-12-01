# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, Dict, cast
from typing_extensions import Literal

import httpx

from ..types import deployment_list_params, deployment_create_params, deployment_follow_params
from .._files import deepcopy_with_paths
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, FileTypes, omit, not_given
from .._utils import transform, extract_files, path_template, async_transform, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._streaming import Stream, AsyncStream
from ..pagination import SyncOffsetPagination, AsyncOffsetPagination
from .._base_client import AsyncPaginator, make_request_options
from .._utils._json import openapi_dumps
from ..types.deployment_list_response import DeploymentListResponse
from ..types.deployment_create_response import DeploymentCreateResponse
from ..types.deployment_follow_response import DeploymentFollowResponse
from ..types.deployment_retrieve_response import DeploymentRetrieveResponse

__all__ = ["DeploymentsResource", "AsyncDeploymentsResource"]


def _extract_json_parts(body: dict[str, object]) -> list[tuple[str, FileTypes]]:
    return [
        (name, (None, openapi_dumps(body.pop(name)), "application/json"))
        for name in ("source", "runtime_policy")
        if isinstance(body.get(name), dict)
    ]


class DeploymentsResource(SyncAPIResource):
    """Create and manage app deployments and stream deployment events."""

    @cached_property
    def with_raw_response(self) -> DeploymentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#accessing-raw-response-data-eg-headers
        """
        return DeploymentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DeploymentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#with_streaming_response
        """
        return DeploymentsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        entrypoint_rel_path: str | Omit = omit,
        env_vars: Dict[str, str] | Omit = omit,
        file: FileTypes | Omit = omit,
        force: bool | Omit = omit,
        region: Literal["aws.us-east-1a"] | Omit = omit,
        runtime_policy: deployment_create_params.RuntimePolicy | Omit = omit,
        source: deployment_create_params.Source | Omit = omit,
        version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DeploymentCreateResponse:
        """
        Create a new deployment.

        Args:
          entrypoint_rel_path: Relative path to the entrypoint of the application

          env_vars: Map of environment variables to set for the deployed application. Each key-value
              pair represents an environment variable.

          file: ZIP file containing the application source directory

          force: Allow overwriting an existing app version

          region: Region for deployment. Currently we only support "aws.us-east-1a"

          runtime_policy: Permissions for each invocation's injected API key. Send this multipart field as
              JSON. Requires scoped deployment enablement. The policy must stay within the
              deployment's project, be a subset of the caller's permissions when the caller
              has a policy, and grant container-wide invocations:write for runtime callbacks.
              It cannot include api_keys:issue_beyond_expiry. Exact resource IDs must exist.
              The policy outlives the deploying credential; each invocation gets a fresh key
              valid for 65 minutes from issuance. When the caller has a policy, omission
              grants project-wide invocations:write for runtime callbacks, plus project-wide
              browsers:create, browsers:use, and browsers:delete for each of those the caller
              holds. A supplied policy must explicitly include invocations:write; it is never
              added automatically. To keep callback-only behavior, send a runtime_policy with
              just that grant. Callers without a policy keep an unrestricted runtime key when
              this field is omitted. Scoped invokers must cover the runtime policy.

          source: Source from which to fetch application code.

          version: Version of the application. Can be any string.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        body: dict[str, object] = deepcopy_with_paths(
            {
                "entrypoint_rel_path": entrypoint_rel_path,
                "env_vars": env_vars,
                "file": file,
                "force": force,
                "region": region,
                "runtime_policy": runtime_policy,
                "source": source,
                "version": version,
            },
            [["file"]],
        )
        files = extract_files(body, paths=[["file"]])
        body = transform(body, deployment_create_params.DeploymentCreateParams)
        files.extend(_extract_json_parts(body))
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return self._post(
            "/deployments",
            body=body,
            files=files,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DeploymentCreateResponse,
        )

    def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeploymentRetrieveResponse:
        """
        Get information about a deployment's status.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/deployments/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeploymentRetrieveResponse,
        )

    def list(
        self,
        *,
        app_name: str | Omit = omit,
        app_version: str | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        query: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncOffsetPagination[DeploymentListResponse]:
        """List deployments.

        Optionally filter by application name and version.

        Args:
          app_name: Filter results by application name.

          app_version: Filter results by application version. Requires app_name to be set.

          limit: Limit the number of deployments to return.

          offset: Offset the number of deployments to return.

          query: Search deployments by ID or app name.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/deployments",
            page=SyncOffsetPagination[DeploymentListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "app_name": app_name,
                        "app_version": app_version,
                        "limit": limit,
                        "offset": offset,
                        "query": query,
                    },
                    deployment_list_params.DeploymentListParams,
                ),
            ),
            model=DeploymentListResponse,
        )

    def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """Stops a running deployment and marks it for deletion.

        If the deployment is
        already in a terminal state (stopped or failed), returns immediately.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/deployments/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def follow(
        self,
        id: str,
        *,
        since: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Stream[DeploymentFollowResponse]:
        """
        Establishes a Server-Sent Events (SSE) stream that delivers real-time logs and
        status updates for a deployment. The stream terminates automatically once the
        deployment reaches a terminal state.

        Args:
          since: Show logs since the given time (RFC timestamps or durations like 5m).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "text/event-stream", **(extra_headers or {})}
        return self._get(
            path_template("/deployments/{id}/events", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"since": since}, deployment_follow_params.DeploymentFollowParams),
            ),
            cast_to=cast(
                Any, DeploymentFollowResponse
            ),  # Union types cannot be passed in as arguments in the type system
            stream=True,
            stream_cls=Stream[DeploymentFollowResponse],
        )


class AsyncDeploymentsResource(AsyncAPIResource):
    """Create and manage app deployments and stream deployment events."""

    @cached_property
    def with_raw_response(self) -> AsyncDeploymentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncDeploymentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDeploymentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#with_streaming_response
        """
        return AsyncDeploymentsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        entrypoint_rel_path: str | Omit = omit,
        env_vars: Dict[str, str] | Omit = omit,
        file: FileTypes | Omit = omit,
        force: bool | Omit = omit,
        region: Literal["aws.us-east-1a"] | Omit = omit,
        runtime_policy: deployment_create_params.RuntimePolicy | Omit = omit,
        source: deployment_create_params.Source | Omit = omit,
        version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DeploymentCreateResponse:
        """
        Create a new deployment.

        Args:
          entrypoint_rel_path: Relative path to the entrypoint of the application

          env_vars: Map of environment variables to set for the deployed application. Each key-value
              pair represents an environment variable.

          file: ZIP file containing the application source directory

          force: Allow overwriting an existing app version

          region: Region for deployment. Currently we only support "aws.us-east-1a"

          runtime_policy: Permissions for each invocation's injected API key. Send this multipart field as
              JSON. Requires scoped deployment enablement. The policy must stay within the
              deployment's project, be a subset of the caller's permissions when the caller
              has a policy, and grant container-wide invocations:write for runtime callbacks.
              It cannot include api_keys:issue_beyond_expiry. Exact resource IDs must exist.
              The policy outlives the deploying credential; each invocation gets a fresh key
              valid for 65 minutes from issuance. When the caller has a policy, omission
              grants project-wide invocations:write for runtime callbacks, plus project-wide
              browsers:create, browsers:use, and browsers:delete for each of those the caller
              holds. A supplied policy must explicitly include invocations:write; it is never
              added automatically. To keep callback-only behavior, send a runtime_policy with
              just that grant. Callers without a policy keep an unrestricted runtime key when
              this field is omitted. Scoped invokers must cover the runtime policy.

          source: Source from which to fetch application code.

          version: Version of the application. Can be any string.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        body: dict[str, object] = deepcopy_with_paths(
            {
                "entrypoint_rel_path": entrypoint_rel_path,
                "env_vars": env_vars,
                "file": file,
                "force": force,
                "region": region,
                "runtime_policy": runtime_policy,
                "source": source,
                "version": version,
            },
            [["file"]],
        )
        files = extract_files(body, paths=[["file"]])
        body = await async_transform(body, deployment_create_params.DeploymentCreateParams)
        files.extend(_extract_json_parts(body))
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return await self._post(
            "/deployments",
            body=body,
            files=files,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DeploymentCreateResponse,
        )

    async def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeploymentRetrieveResponse:
        """
        Get information about a deployment's status.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/deployments/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeploymentRetrieveResponse,
        )

    def list(
        self,
        *,
        app_name: str | Omit = omit,
        app_version: str | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        query: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[DeploymentListResponse, AsyncOffsetPagination[DeploymentListResponse]]:
        """List deployments.

        Optionally filter by application name and version.

        Args:
          app_name: Filter results by application name.

          app_version: Filter results by application version. Requires app_name to be set.

          limit: Limit the number of deployments to return.

          offset: Offset the number of deployments to return.

          query: Search deployments by ID or app name.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/deployments",
            page=AsyncOffsetPagination[DeploymentListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "app_name": app_name,
                        "app_version": app_version,
                        "limit": limit,
                        "offset": offset,
                        "query": query,
                    },
                    deployment_list_params.DeploymentListParams,
                ),
            ),
            model=DeploymentListResponse,
        )

    async def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """Stops a running deployment and marks it for deletion.

        If the deployment is
        already in a terminal state (stopped or failed), returns immediately.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/deployments/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def follow(
        self,
        id: str,
        *,
        since: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncStream[DeploymentFollowResponse]:
        """
        Establishes a Server-Sent Events (SSE) stream that delivers real-time logs and
        status updates for a deployment. The stream terminates automatically once the
        deployment reaches a terminal state.

        Args:
          since: Show logs since the given time (RFC timestamps or durations like 5m).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "text/event-stream", **(extra_headers or {})}
        return await self._get(
            path_template("/deployments/{id}/events", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"since": since}, deployment_follow_params.DeploymentFollowParams),
            ),
            cast_to=cast(
                Any, DeploymentFollowResponse
            ),  # Union types cannot be passed in as arguments in the type system
            stream=True,
            stream_cls=AsyncStream[DeploymentFollowResponse],
        )


class DeploymentsResourceWithRawResponse:
    def __init__(self, deployments: DeploymentsResource) -> None:
        self._deployments = deployments

        self.create = to_raw_response_wrapper(
            deployments.create,
        )
        self.retrieve = to_raw_response_wrapper(
            deployments.retrieve,
        )
        self.list = to_raw_response_wrapper(
            deployments.list,
        )
        self.delete = to_raw_response_wrapper(
            deployments.delete,
        )
        self.follow = to_raw_response_wrapper(
            deployments.follow,
        )


class AsyncDeploymentsResourceWithRawResponse:
    def __init__(self, deployments: AsyncDeploymentsResource) -> None:
        self._deployments = deployments

        self.create = async_to_raw_response_wrapper(
            deployments.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            deployments.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            deployments.list,
        )
        self.delete = async_to_raw_response_wrapper(
            deployments.delete,
        )
        self.follow = async_to_raw_response_wrapper(
            deployments.follow,
        )


class DeploymentsResourceWithStreamingResponse:
    def __init__(self, deployments: DeploymentsResource) -> None:
        self._deployments = deployments

        self.create = to_streamed_response_wrapper(
            deployments.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            deployments.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            deployments.list,
        )
        self.delete = to_streamed_response_wrapper(
            deployments.delete,
        )
        self.follow = to_streamed_response_wrapper(
            deployments.follow,
        )


class AsyncDeploymentsResourceWithStreamingResponse:
    def __init__(self, deployments: AsyncDeploymentsResource) -> None:
        self._deployments = deployments

        self.create = async_to_streamed_response_wrapper(
            deployments.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            deployments.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            deployments.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            deployments.delete,
        )
        self.follow = async_to_streamed_response_wrapper(
            deployments.follow,
        )
