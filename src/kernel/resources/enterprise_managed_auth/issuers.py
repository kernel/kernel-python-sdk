# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncOffsetPagination, AsyncOffsetPagination
from ..._base_client import AsyncPaginator, make_request_options
from ...types.enterprise_managed_auth import (
    EnterpriseManagedAuthIssuerKind,
    EnterpriseManagedAuthProjectScopeMode,
    issuer_list_params,
    issuer_create_params,
    issuer_update_params,
)
from ...types.enterprise_managed_auth.enterprise_managed_auth_issuer import EnterpriseManagedAuthIssuer
from ...types.enterprise_managed_auth.enterprise_managed_auth_issuer_kind import EnterpriseManagedAuthIssuerKind
from ...types.enterprise_managed_auth.enterprise_managed_auth_sso_config_param import (
    EnterpriseManagedAuthSSOConfigParam,
)
from ...types.enterprise_managed_auth.enterprise_managed_auth_project_scope_mode import (
    EnterpriseManagedAuthProjectScopeMode,
)

__all__ = ["IssuersResource", "AsyncIssuersResource"]


class IssuersResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> IssuersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#accessing-raw-response-data-eg-headers
        """
        return IssuersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> IssuersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#with_streaming_response
        """
        return IssuersResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        issuer_kind: EnterpriseManagedAuthIssuerKind,
        issuer_url: str,
        name: str,
        project_scope_mode: EnterpriseManagedAuthProjectScopeMode,
        admin_policy_options: SequenceNotStr[str] | Omit = omit,
        allowed_client_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        jit_project_auto_create: bool | Omit = omit,
        member_policy_options: SequenceNotStr[str] | Omit = omit,
        selected_project_id: str | Omit = omit,
        sso: EnterpriseManagedAuthSSOConfigParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EnterpriseManagedAuthIssuer:
        """Trusts an issuer of identity assertions.

        An issuer URL can be trusted by one
        organization only; a URL another organization trusts is refused with 409.
        Signed-in organization administrators only. API keys, OAuth and Enterprise
        Managed Auth access tokens, and service accounts are refused.

        Args:
          issuer_kind: Who signs the issuer's assertions. claude: a Claude organization, at
              https://identity.anthropic.com/issuers/<issuer-id>, a host reserved for this
              kind; members are matched by verified email. idp: any other identity provider.
              With sso set, members are matched by the single sign-on subject of the bound
              enterprise connection and never by email. Without sso, members are matched by
              verified email and only confidential clients listed in allowed_client_ids may
              present its assertions.

          project_scope_mode: Which project an issuer's access tokens are bound to. selected_project: one
              chosen project. all_projects: every project of the organization, including
              future ones. per_user_project: each member's own personal project.

          allowed_client_ids: Required for idp issuers, which must list every client. An idp issuer with sso
              lists Claude's client ID when it serves Claude; one without sso may list
              confidential clients only.

          member_policy_options: Defaults to the permissions that view and use project resources.

          selected_project_id: Required for selected_project.

          sso: Binds an idp issuer to one of the organization's active enterprise connections.
              The protocol and issuer are read from the connection.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/org/enterprise_managed_auth/issuers",
            body=maybe_transform(
                {
                    "issuer_kind": issuer_kind,
                    "issuer_url": issuer_url,
                    "name": name,
                    "project_scope_mode": project_scope_mode,
                    "admin_policy_options": admin_policy_options,
                    "allowed_client_ids": allowed_client_ids,
                    "enabled": enabled,
                    "jit_project_auto_create": jit_project_auto_create,
                    "member_policy_options": member_policy_options,
                    "selected_project_id": selected_project_id,
                    "sso": sso,
                },
                issuer_create_params.IssuerCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EnterpriseManagedAuthIssuer,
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
    ) -> EnterpriseManagedAuthIssuer:
        """Signed-in organization administrators only.

        API keys, OAuth and Enterprise
        Managed Auth access tokens, and service accounts are refused.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/org/enterprise_managed_auth/issuers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EnterpriseManagedAuthIssuer,
        )

    def update(
        self,
        id: str,
        *,
        expected_version: int,
        admin_policy_options: Optional[SequenceNotStr[str]] | Omit = omit,
        allowed_client_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        jit_project_auto_create: bool | Omit = omit,
        member_policy_options: SequenceNotStr[str] | Omit = omit,
        name: str | Omit = omit,
        project_scope_mode: EnterpriseManagedAuthProjectScopeMode | Omit = omit,
        selected_project_id: Optional[str] | Omit = omit,
        sso: Optional[EnterpriseManagedAuthSSOConfigParam] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EnterpriseManagedAuthIssuer:
        """Partially updates the issuer's editable configuration.

        Omitted fields stay
        unchanged; pass null to clear nullable fields. Disabling an issuer with only
        enabled=false skips project and enterprise connection revalidation and skips
        subject-link indexing. Any change other than the name ends the access tokens
        issued through the issuer. Signed-in organization administrators only. API keys,
        OAuth and Enterprise Managed Auth access tokens, and service accounts are
        refused.

        Args:
          expected_version: The security_version the caller read. The update is refused if the issuer
              changed since.

          admin_policy_options: Omit to leave unchanged; pass null to clear the administrator override.

          jit_project_auto_create: Omit to leave unchanged; set to false when switching project_scope_mode away
              from per_user_project.

          project_scope_mode: Which project an issuer's access tokens are bound to. selected_project: one
              chosen project. all_projects: every project of the organization, including
              future ones. per_user_project: each member's own personal project.

          selected_project_id: Omit to leave unchanged; pass null when switching away from selected_project.

          sso: Binds an idp issuer to one of the organization's active enterprise connections.
              The protocol and issuer are read from the connection.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template("/org/enterprise_managed_auth/issuers/{id}", id=id),
            body=maybe_transform(
                {
                    "expected_version": expected_version,
                    "admin_policy_options": admin_policy_options,
                    "allowed_client_ids": allowed_client_ids,
                    "enabled": enabled,
                    "jit_project_auto_create": jit_project_auto_create,
                    "member_policy_options": member_policy_options,
                    "name": name,
                    "project_scope_mode": project_scope_mode,
                    "selected_project_id": selected_project_id,
                    "sso": sso,
                },
                issuer_update_params.IssuerUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EnterpriseManagedAuthIssuer,
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncOffsetPagination[EnterpriseManagedAuthIssuer]:
        """Signed-in organization administrators only.

        API keys, OAuth and Enterprise
        Managed Auth access tokens, and service accounts are refused.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/org/enterprise_managed_auth/issuers",
            page=SyncOffsetPagination[EnterpriseManagedAuthIssuer],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "offset": offset,
                    },
                    issuer_list_params.IssuerListParams,
                ),
            ),
            model=EnterpriseManagedAuthIssuer,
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
        """
        Stops trusting the issuer, ends the access tokens issued through it, and frees
        its URL for other organizations. Signed-in organization administrators only. API
        keys, OAuth and Enterprise Managed Auth access tokens, and service accounts are
        refused.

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
            path_template("/org/enterprise_managed_auth/issuers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )


class AsyncIssuersResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncIssuersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncIssuersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncIssuersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#with_streaming_response
        """
        return AsyncIssuersResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        issuer_kind: EnterpriseManagedAuthIssuerKind,
        issuer_url: str,
        name: str,
        project_scope_mode: EnterpriseManagedAuthProjectScopeMode,
        admin_policy_options: SequenceNotStr[str] | Omit = omit,
        allowed_client_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        jit_project_auto_create: bool | Omit = omit,
        member_policy_options: SequenceNotStr[str] | Omit = omit,
        selected_project_id: str | Omit = omit,
        sso: EnterpriseManagedAuthSSOConfigParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EnterpriseManagedAuthIssuer:
        """Trusts an issuer of identity assertions.

        An issuer URL can be trusted by one
        organization only; a URL another organization trusts is refused with 409.
        Signed-in organization administrators only. API keys, OAuth and Enterprise
        Managed Auth access tokens, and service accounts are refused.

        Args:
          issuer_kind: Who signs the issuer's assertions. claude: a Claude organization, at
              https://identity.anthropic.com/issuers/<issuer-id>, a host reserved for this
              kind; members are matched by verified email. idp: any other identity provider.
              With sso set, members are matched by the single sign-on subject of the bound
              enterprise connection and never by email. Without sso, members are matched by
              verified email and only confidential clients listed in allowed_client_ids may
              present its assertions.

          project_scope_mode: Which project an issuer's access tokens are bound to. selected_project: one
              chosen project. all_projects: every project of the organization, including
              future ones. per_user_project: each member's own personal project.

          allowed_client_ids: Required for idp issuers, which must list every client. An idp issuer with sso
              lists Claude's client ID when it serves Claude; one without sso may list
              confidential clients only.

          member_policy_options: Defaults to the permissions that view and use project resources.

          selected_project_id: Required for selected_project.

          sso: Binds an idp issuer to one of the organization's active enterprise connections.
              The protocol and issuer are read from the connection.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/org/enterprise_managed_auth/issuers",
            body=await async_maybe_transform(
                {
                    "issuer_kind": issuer_kind,
                    "issuer_url": issuer_url,
                    "name": name,
                    "project_scope_mode": project_scope_mode,
                    "admin_policy_options": admin_policy_options,
                    "allowed_client_ids": allowed_client_ids,
                    "enabled": enabled,
                    "jit_project_auto_create": jit_project_auto_create,
                    "member_policy_options": member_policy_options,
                    "selected_project_id": selected_project_id,
                    "sso": sso,
                },
                issuer_create_params.IssuerCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EnterpriseManagedAuthIssuer,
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
    ) -> EnterpriseManagedAuthIssuer:
        """Signed-in organization administrators only.

        API keys, OAuth and Enterprise
        Managed Auth access tokens, and service accounts are refused.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/org/enterprise_managed_auth/issuers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EnterpriseManagedAuthIssuer,
        )

    async def update(
        self,
        id: str,
        *,
        expected_version: int,
        admin_policy_options: Optional[SequenceNotStr[str]] | Omit = omit,
        allowed_client_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        jit_project_auto_create: bool | Omit = omit,
        member_policy_options: SequenceNotStr[str] | Omit = omit,
        name: str | Omit = omit,
        project_scope_mode: EnterpriseManagedAuthProjectScopeMode | Omit = omit,
        selected_project_id: Optional[str] | Omit = omit,
        sso: Optional[EnterpriseManagedAuthSSOConfigParam] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EnterpriseManagedAuthIssuer:
        """Partially updates the issuer's editable configuration.

        Omitted fields stay
        unchanged; pass null to clear nullable fields. Disabling an issuer with only
        enabled=false skips project and enterprise connection revalidation and skips
        subject-link indexing. Any change other than the name ends the access tokens
        issued through the issuer. Signed-in organization administrators only. API keys,
        OAuth and Enterprise Managed Auth access tokens, and service accounts are
        refused.

        Args:
          expected_version: The security_version the caller read. The update is refused if the issuer
              changed since.

          admin_policy_options: Omit to leave unchanged; pass null to clear the administrator override.

          jit_project_auto_create: Omit to leave unchanged; set to false when switching project_scope_mode away
              from per_user_project.

          project_scope_mode: Which project an issuer's access tokens are bound to. selected_project: one
              chosen project. all_projects: every project of the organization, including
              future ones. per_user_project: each member's own personal project.

          selected_project_id: Omit to leave unchanged; pass null when switching away from selected_project.

          sso: Binds an idp issuer to one of the organization's active enterprise connections.
              The protocol and issuer are read from the connection.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template("/org/enterprise_managed_auth/issuers/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "expected_version": expected_version,
                    "admin_policy_options": admin_policy_options,
                    "allowed_client_ids": allowed_client_ids,
                    "enabled": enabled,
                    "jit_project_auto_create": jit_project_auto_create,
                    "member_policy_options": member_policy_options,
                    "name": name,
                    "project_scope_mode": project_scope_mode,
                    "selected_project_id": selected_project_id,
                    "sso": sso,
                },
                issuer_update_params.IssuerUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EnterpriseManagedAuthIssuer,
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[EnterpriseManagedAuthIssuer, AsyncOffsetPagination[EnterpriseManagedAuthIssuer]]:
        """Signed-in organization administrators only.

        API keys, OAuth and Enterprise
        Managed Auth access tokens, and service accounts are refused.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/org/enterprise_managed_auth/issuers",
            page=AsyncOffsetPagination[EnterpriseManagedAuthIssuer],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "offset": offset,
                    },
                    issuer_list_params.IssuerListParams,
                ),
            ),
            model=EnterpriseManagedAuthIssuer,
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
        """
        Stops trusting the issuer, ends the access tokens issued through it, and frees
        its URL for other organizations. Signed-in organization administrators only. API
        keys, OAuth and Enterprise Managed Auth access tokens, and service accounts are
        refused.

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
            path_template("/org/enterprise_managed_auth/issuers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )


class IssuersResourceWithRawResponse:
    def __init__(self, issuers: IssuersResource) -> None:
        self._issuers = issuers

        self.create = to_raw_response_wrapper(
            issuers.create,
        )
        self.retrieve = to_raw_response_wrapper(
            issuers.retrieve,
        )
        self.update = to_raw_response_wrapper(
            issuers.update,
        )
        self.list = to_raw_response_wrapper(
            issuers.list,
        )
        self.delete = to_raw_response_wrapper(
            issuers.delete,
        )


class AsyncIssuersResourceWithRawResponse:
    def __init__(self, issuers: AsyncIssuersResource) -> None:
        self._issuers = issuers

        self.create = async_to_raw_response_wrapper(
            issuers.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            issuers.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            issuers.update,
        )
        self.list = async_to_raw_response_wrapper(
            issuers.list,
        )
        self.delete = async_to_raw_response_wrapper(
            issuers.delete,
        )


class IssuersResourceWithStreamingResponse:
    def __init__(self, issuers: IssuersResource) -> None:
        self._issuers = issuers

        self.create = to_streamed_response_wrapper(
            issuers.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            issuers.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            issuers.update,
        )
        self.list = to_streamed_response_wrapper(
            issuers.list,
        )
        self.delete = to_streamed_response_wrapper(
            issuers.delete,
        )


class AsyncIssuersResourceWithStreamingResponse:
    def __init__(self, issuers: AsyncIssuersResource) -> None:
        self._issuers = issuers

        self.create = async_to_streamed_response_wrapper(
            issuers.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            issuers.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            issuers.update,
        )
        self.list = async_to_streamed_response_wrapper(
            issuers.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            issuers.delete,
        )
