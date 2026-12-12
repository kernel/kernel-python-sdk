# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ...types import enterprise_managed_auth_update_params
from .issuers import (
    IssuersResource,
    AsyncIssuersResource,
    IssuersResourceWithRawResponse,
    AsyncIssuersResourceWithRawResponse,
    IssuersResourceWithStreamingResponse,
    AsyncIssuersResourceWithStreamingResponse,
)
from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .connections import (
    ConnectionsResource,
    AsyncConnectionsResource,
    ConnectionsResourceWithRawResponse,
    AsyncConnectionsResourceWithRawResponse,
    ConnectionsResourceWithStreamingResponse,
    AsyncConnectionsResourceWithStreamingResponse,
)
from .permissions import (
    PermissionsResource,
    AsyncPermissionsResource,
    PermissionsResourceWithRawResponse,
    AsyncPermissionsResourceWithRawResponse,
    PermissionsResourceWithStreamingResponse,
    AsyncPermissionsResourceWithStreamingResponse,
)
from ..._base_client import make_request_options
from ...types.enterprise_managed_auth_settings import EnterpriseManagedAuthSettings

__all__ = ["EnterpriseManagedAuthResource", "AsyncEnterpriseManagedAuthResource"]


class EnterpriseManagedAuthResource(SyncAPIResource):
    @cached_property
    def issuers(self) -> IssuersResource:
        return IssuersResource(self._client)

    @cached_property
    def connections(self) -> ConnectionsResource:
        return ConnectionsResource(self._client)

    @cached_property
    def permissions(self) -> PermissionsResource:
        return PermissionsResource(self._client)

    @cached_property
    def with_raw_response(self) -> EnterpriseManagedAuthResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#accessing-raw-response-data-eg-headers
        """
        return EnterpriseManagedAuthResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EnterpriseManagedAuthResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#with_streaming_response
        """
        return EnterpriseManagedAuthResourceWithStreamingResponse(self)

    def retrieve(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EnterpriseManagedAuthSettings:
        """
        Returns whether the organization accepts identity assertions and the tenant ID
        to give an issuer. Signed-in organization administrators only. API keys, OAuth
        and Enterprise Managed Auth access tokens, and service accounts are refused.
        """
        return self._get(
            "/org/enterprise_managed_auth",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EnterpriseManagedAuthSettings,
        )

    def update(
        self,
        *,
        enabled: bool,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EnterpriseManagedAuthSettings:
        """Turning it off ends every access token issued through it.

        Signed-in organization
        administrators only. API keys, OAuth and Enterprise Managed Auth access tokens,
        and service accounts are refused.

        Args:
          enabled: Turning Enterprise Managed Auth off ends every access token issued through it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._patch(
            "/org/enterprise_managed_auth",
            body=maybe_transform(
                {"enabled": enabled}, enterprise_managed_auth_update_params.EnterpriseManagedAuthUpdateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EnterpriseManagedAuthSettings,
        )


class AsyncEnterpriseManagedAuthResource(AsyncAPIResource):
    @cached_property
    def issuers(self) -> AsyncIssuersResource:
        return AsyncIssuersResource(self._client)

    @cached_property
    def connections(self) -> AsyncConnectionsResource:
        return AsyncConnectionsResource(self._client)

    @cached_property
    def permissions(self) -> AsyncPermissionsResource:
        return AsyncPermissionsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncEnterpriseManagedAuthResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncEnterpriseManagedAuthResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncEnterpriseManagedAuthResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#with_streaming_response
        """
        return AsyncEnterpriseManagedAuthResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EnterpriseManagedAuthSettings:
        """
        Returns whether the organization accepts identity assertions and the tenant ID
        to give an issuer. Signed-in organization administrators only. API keys, OAuth
        and Enterprise Managed Auth access tokens, and service accounts are refused.
        """
        return await self._get(
            "/org/enterprise_managed_auth",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EnterpriseManagedAuthSettings,
        )

    async def update(
        self,
        *,
        enabled: bool,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EnterpriseManagedAuthSettings:
        """Turning it off ends every access token issued through it.

        Signed-in organization
        administrators only. API keys, OAuth and Enterprise Managed Auth access tokens,
        and service accounts are refused.

        Args:
          enabled: Turning Enterprise Managed Auth off ends every access token issued through it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._patch(
            "/org/enterprise_managed_auth",
            body=await async_maybe_transform(
                {"enabled": enabled}, enterprise_managed_auth_update_params.EnterpriseManagedAuthUpdateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EnterpriseManagedAuthSettings,
        )


class EnterpriseManagedAuthResourceWithRawResponse:
    def __init__(self, enterprise_managed_auth: EnterpriseManagedAuthResource) -> None:
        self._enterprise_managed_auth = enterprise_managed_auth

        self.retrieve = to_raw_response_wrapper(
            enterprise_managed_auth.retrieve,
        )
        self.update = to_raw_response_wrapper(
            enterprise_managed_auth.update,
        )

    @cached_property
    def issuers(self) -> IssuersResourceWithRawResponse:
        return IssuersResourceWithRawResponse(self._enterprise_managed_auth.issuers)

    @cached_property
    def connections(self) -> ConnectionsResourceWithRawResponse:
        return ConnectionsResourceWithRawResponse(self._enterprise_managed_auth.connections)

    @cached_property
    def permissions(self) -> PermissionsResourceWithRawResponse:
        return PermissionsResourceWithRawResponse(self._enterprise_managed_auth.permissions)


class AsyncEnterpriseManagedAuthResourceWithRawResponse:
    def __init__(self, enterprise_managed_auth: AsyncEnterpriseManagedAuthResource) -> None:
        self._enterprise_managed_auth = enterprise_managed_auth

        self.retrieve = async_to_raw_response_wrapper(
            enterprise_managed_auth.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            enterprise_managed_auth.update,
        )

    @cached_property
    def issuers(self) -> AsyncIssuersResourceWithRawResponse:
        return AsyncIssuersResourceWithRawResponse(self._enterprise_managed_auth.issuers)

    @cached_property
    def connections(self) -> AsyncConnectionsResourceWithRawResponse:
        return AsyncConnectionsResourceWithRawResponse(self._enterprise_managed_auth.connections)

    @cached_property
    def permissions(self) -> AsyncPermissionsResourceWithRawResponse:
        return AsyncPermissionsResourceWithRawResponse(self._enterprise_managed_auth.permissions)


class EnterpriseManagedAuthResourceWithStreamingResponse:
    def __init__(self, enterprise_managed_auth: EnterpriseManagedAuthResource) -> None:
        self._enterprise_managed_auth = enterprise_managed_auth

        self.retrieve = to_streamed_response_wrapper(
            enterprise_managed_auth.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            enterprise_managed_auth.update,
        )

    @cached_property
    def issuers(self) -> IssuersResourceWithStreamingResponse:
        return IssuersResourceWithStreamingResponse(self._enterprise_managed_auth.issuers)

    @cached_property
    def connections(self) -> ConnectionsResourceWithStreamingResponse:
        return ConnectionsResourceWithStreamingResponse(self._enterprise_managed_auth.connections)

    @cached_property
    def permissions(self) -> PermissionsResourceWithStreamingResponse:
        return PermissionsResourceWithStreamingResponse(self._enterprise_managed_auth.permissions)


class AsyncEnterpriseManagedAuthResourceWithStreamingResponse:
    def __init__(self, enterprise_managed_auth: AsyncEnterpriseManagedAuthResource) -> None:
        self._enterprise_managed_auth = enterprise_managed_auth

        self.retrieve = async_to_streamed_response_wrapper(
            enterprise_managed_auth.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            enterprise_managed_auth.update,
        )

    @cached_property
    def issuers(self) -> AsyncIssuersResourceWithStreamingResponse:
        return AsyncIssuersResourceWithStreamingResponse(self._enterprise_managed_auth.issuers)

    @cached_property
    def connections(self) -> AsyncConnectionsResourceWithStreamingResponse:
        return AsyncConnectionsResourceWithStreamingResponse(self._enterprise_managed_auth.connections)

    @cached_property
    def permissions(self) -> AsyncPermissionsResourceWithStreamingResponse:
        return AsyncPermissionsResourceWithStreamingResponse(self._enterprise_managed_auth.permissions)
