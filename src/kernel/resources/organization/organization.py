# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .usage import (
    UsageResource,
    AsyncUsageResource,
    UsageResourceWithRawResponse,
    AsyncUsageResourceWithRawResponse,
    UsageResourceWithStreamingResponse,
    AsyncUsageResourceWithStreamingResponse,
)
from .limits import (
    LimitsResource,
    AsyncLimitsResource,
    LimitsResourceWithRawResponse,
    AsyncLimitsResourceWithRawResponse,
    LimitsResourceWithStreamingResponse,
    AsyncLimitsResourceWithStreamingResponse,
)
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from .entitlements import (
    EntitlementsResource,
    AsyncEntitlementsResource,
    EntitlementsResourceWithRawResponse,
    AsyncEntitlementsResourceWithRawResponse,
    EntitlementsResourceWithStreamingResponse,
    AsyncEntitlementsResourceWithStreamingResponse,
)

__all__ = ["OrganizationResource", "AsyncOrganizationResource"]


class OrganizationResource(SyncAPIResource):
    @cached_property
    def entitlements(self) -> EntitlementsResource:
        """Read and manage organization-level limits."""
        return EntitlementsResource(self._client)

    @cached_property
    def limits(self) -> LimitsResource:
        """Read and manage organization-level limits."""
        return LimitsResource(self._client)

    @cached_property
    def usage(self) -> UsageResource:
        """Read and manage organization-level limits."""
        return UsageResource(self._client)

    @cached_property
    def with_raw_response(self) -> OrganizationResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#accessing-raw-response-data-eg-headers
        """
        return OrganizationResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> OrganizationResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#with_streaming_response
        """
        return OrganizationResourceWithStreamingResponse(self)


class AsyncOrganizationResource(AsyncAPIResource):
    @cached_property
    def entitlements(self) -> AsyncEntitlementsResource:
        """Read and manage organization-level limits."""
        return AsyncEntitlementsResource(self._client)

    @cached_property
    def limits(self) -> AsyncLimitsResource:
        """Read and manage organization-level limits."""
        return AsyncLimitsResource(self._client)

    @cached_property
    def usage(self) -> AsyncUsageResource:
        """Read and manage organization-level limits."""
        return AsyncUsageResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncOrganizationResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncOrganizationResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncOrganizationResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#with_streaming_response
        """
        return AsyncOrganizationResourceWithStreamingResponse(self)


class OrganizationResourceWithRawResponse:
    def __init__(self, organization: OrganizationResource) -> None:
        self._organization = organization

    @cached_property
    def entitlements(self) -> EntitlementsResourceWithRawResponse:
        """Read and manage organization-level limits."""
        return EntitlementsResourceWithRawResponse(self._organization.entitlements)

    @cached_property
    def limits(self) -> LimitsResourceWithRawResponse:
        """Read and manage organization-level limits."""
        return LimitsResourceWithRawResponse(self._organization.limits)

    @cached_property
    def usage(self) -> UsageResourceWithRawResponse:
        """Read and manage organization-level limits."""
        return UsageResourceWithRawResponse(self._organization.usage)


class AsyncOrganizationResourceWithRawResponse:
    def __init__(self, organization: AsyncOrganizationResource) -> None:
        self._organization = organization

    @cached_property
    def entitlements(self) -> AsyncEntitlementsResourceWithRawResponse:
        """Read and manage organization-level limits."""
        return AsyncEntitlementsResourceWithRawResponse(self._organization.entitlements)

    @cached_property
    def limits(self) -> AsyncLimitsResourceWithRawResponse:
        """Read and manage organization-level limits."""
        return AsyncLimitsResourceWithRawResponse(self._organization.limits)

    @cached_property
    def usage(self) -> AsyncUsageResourceWithRawResponse:
        """Read and manage organization-level limits."""
        return AsyncUsageResourceWithRawResponse(self._organization.usage)


class OrganizationResourceWithStreamingResponse:
    def __init__(self, organization: OrganizationResource) -> None:
        self._organization = organization

    @cached_property
    def entitlements(self) -> EntitlementsResourceWithStreamingResponse:
        """Read and manage organization-level limits."""
        return EntitlementsResourceWithStreamingResponse(self._organization.entitlements)

    @cached_property
    def limits(self) -> LimitsResourceWithStreamingResponse:
        """Read and manage organization-level limits."""
        return LimitsResourceWithStreamingResponse(self._organization.limits)

    @cached_property
    def usage(self) -> UsageResourceWithStreamingResponse:
        """Read and manage organization-level limits."""
        return UsageResourceWithStreamingResponse(self._organization.usage)


class AsyncOrganizationResourceWithStreamingResponse:
    def __init__(self, organization: AsyncOrganizationResource) -> None:
        self._organization = organization

    @cached_property
    def entitlements(self) -> AsyncEntitlementsResourceWithStreamingResponse:
        """Read and manage organization-level limits."""
        return AsyncEntitlementsResourceWithStreamingResponse(self._organization.entitlements)

    @cached_property
    def limits(self) -> AsyncLimitsResourceWithStreamingResponse:
        """Read and manage organization-level limits."""
        return AsyncLimitsResourceWithStreamingResponse(self._organization.limits)

    @cached_property
    def usage(self) -> AsyncUsageResourceWithStreamingResponse:
        """Read and manage organization-level limits."""
        return AsyncUsageResourceWithStreamingResponse(self._organization.usage)
