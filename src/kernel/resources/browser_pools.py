# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable, Optional
from typing_extensions import Literal

import httpx

from ..types import (
    BrowserMemoryRequest,
    browser_pool_list_params,
    browser_pool_create_params,
    browser_pool_delete_params,
    browser_pool_update_params,
    browser_pool_acquire_params,
    browser_pool_release_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncOffsetPagination, AsyncOffsetPagination
from .._base_client import AsyncPaginator, make_request_options
from ..types.tags_param import TagsParam
from ..types.browser_pool import BrowserPool
from ..types.vault_reference_param import VaultReferenceParam
from ..types.browser_memory_request import BrowserMemoryRequest
from ..types.browser_proxy_config_param import BrowserProxyConfigParam
from ..types.browser_captcha_solver_param import BrowserCaptchaSolverParam
from ..types.browser_network_config_param import BrowserNetworkConfigParam
from ..types.browser_pool_acquire_response import BrowserPoolAcquireResponse
from ..types.shared_params.browser_profile import BrowserProfile
from ..types.browser_location_request_param import BrowserLocationRequestParam
from ..types.shared_params.browser_viewport import BrowserViewport
from ..types.shared_params.browser_extension import BrowserExtension
from ..types.browser_challenge_handling_param import BrowserChallengeHandlingParam

__all__ = ["BrowserPoolsResource", "AsyncBrowserPoolsResource"]


class BrowserPoolsResource(SyncAPIResource):
    """Create and manage browser pools for acquiring and releasing browsers."""

    @cached_property
    def with_raw_response(self) -> BrowserPoolsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#accessing-raw-response-data-eg-headers
        """
        return BrowserPoolsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BrowserPoolsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#with_streaming_response
        """
        return BrowserPoolsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        size: int,
        captcha_solver: BrowserCaptchaSolverParam | Omit = omit,
        challenge_handling: BrowserChallengeHandlingParam | Omit = omit,
        chrome_policy: Dict[str, object] | Omit = omit,
        extensions: Iterable[BrowserExtension] | Omit = omit,
        fill_rate_per_minute: int | Omit = omit,
        headless: bool | Omit = omit,
        kiosk_mode: bool | Omit = omit,
        memory: BrowserMemoryRequest | Omit = omit,
        name: str | Omit = omit,
        network: BrowserNetworkConfigParam | Omit = omit,
        profile: browser_pool_create_params.Profile | Omit = omit,
        proxy: BrowserProxyConfigParam | Omit = omit,
        proxy_id: str | Omit = omit,
        refresh_on_profile_update: bool | Omit = omit,
        region: Literal["us-east", "us-west", "eu-west", "ap-southeast"] | Omit = omit,
        standby_idle_timeout_seconds: int | Omit = omit,
        start_replay: bool | Omit = omit,
        start_url: str | Omit = omit,
        stealth: bool | Omit = omit,
        telemetry: Optional[browser_pool_create_params.Telemetry] | Omit = omit,
        timeout_seconds: int | Omit = omit,
        viewport: BrowserViewport | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BrowserPool:
        """Create a new browser pool with the specified configuration and size.

        Pooled
        browsers load their profile read-only: any save_changes on the profile is
        ignored (not rejected), so pooled browsers never persist changes back to the
        profile.

        Args:
          size: Number of browsers to maintain in the pool. The maximum size is determined by
              your organization's pooled sessions limit (the sum of all pool sizes cannot
              exceed your limit).

          captcha_solver: Deprecated alias of challenge_handling. Cannot be combined with a different
              challenge_handling value.

          challenge_handling: Automatic challenge handling, including CAPTCHA solving, for browsers in this
              pool. Disabled by default. Enabling it does not select a proxy: when proxy and
              proxy_id are omitted, browsers use direct egress unless stealth=true. Set
              proxy.mode=auto for Kernel's default stealth proxy.

          chrome_policy: Custom Chrome enterprise policy overrides applied to all browsers in this pool.
              Keys are Chrome enterprise policy names; values must match their expected types.
              Blocked: kernel-managed policies (extensions, proxy, CDP/automation). See
              https://chromeenterprise.google/policies/ The serialized JSON payload is capped
              at 5 MiB.

          extensions: List of browser extensions to load into the session. Provide each by id or name.

          fill_rate_per_minute: Percentage of the pool to fill per minute. Defaults to 25. The cap is 25 for
              most organizations but can be raised per-organization, so only the lower bound
              is enforced here.

          headless: If true, launches the browser using a headless image. Defaults to false.

          kiosk_mode: If true, launches the browser in kiosk mode to hide address bar and tabs in live
              view. Defaults to false.

          memory: Memory for browsers in this pool. Headless: 1GiB (default), 2GiB, or 4GiB.
              Headful: 8GiB (default) or 16GiB.

          name: Optional name for the browser pool. Must be unique within the project.

          network: Network configuration applied to browsers in this pool. Egress allowlists and
              proxy routes require proxy-v3; the pool will not provision browsers through
              Envoy if proxy-v3 is unavailable.

          profile: Profile configuration for browsers in a pool. Provide either id or name.
              Profiles must be created beforehand. Unlike single browser sessions, pools load
              the profile read-only and never persist changes back to it, so save_changes is
              omitted here. Any save_changes value sent on a pool profile is silently ignored
              rather than rejected.

          proxy: Proxy configuration for browsers in this pool. Provide exactly one of mode, id,
              or name. Cannot be combined with proxy_id. Omit to use direct egress, or
              Kernel's default stealth proxy when stealth=true. Set mode to direct to force
              direct egress. Set mode to auto to use Kernel's default stealth proxy when
              challenge_handling.enabled=true, or direct egress otherwise. Select id or name
              to use that proxy. Proxy selection does not change challenge handling behavior.

          proxy_id: Optional proxy to associate to browsers in this pool. Must reference a proxy in
              the same project as the pool. Cannot be combined with proxy. Deprecated in favor
              of proxy.

          refresh_on_profile_update: When true, flush idle browsers when the profile the pool uses is updated, so
              pool browsers pick up the latest profile data. When a profile is provided during
              creation, this defaults to true. Requires a profile to be set on the pool.

          region: Geographic region for the browser pool. It is fixed once the pool is created.
              Region selection requires a Start-Up or Enterprise plan, defaults to us-east
              when omitted on create.

          standby_idle_timeout_seconds: Seconds a browser acquired from this pool waits after its last connection closes
              before entering standby. Defaults to the platform default when omitted. Minimum
              10, maximum 300. Idle browsers in the pool use the platform default, and a
              released browser returns to it. An acquired browser can override the pool's
              value with PATCH /browsers/{id_or_name}.

          start_replay: Start replay recording automatically when a browser is acquired from this pool.

          start_url: Optional URL to navigate to when a new browser is warmed into the pool.
              Best-effort: failures to navigate do not fail pool fill. Only applied to
              newly-warmed browsers; browsers reused via release/acquire keep whatever URL the
              previous lease left them on. Accepts any URL Chromium can resolve, including
              chrome:// pages.

          stealth: If true, enables challenge handling and, when proxy and proxy_id are omitted,
              uses Kernel's default stealth proxy. Defaults to false. Cannot be combined with
              challenge_handling.enabled=false. Deprecated in favor of challenge_handling and
              proxy.

          telemetry: Telemetry configuration applied to browsers warmed into this pool. Set enabled
              to true to start capture using the default set, or provide browser category
              settings. If omitted, null, set to an empty object ({}), set to enabled: false
              without browser category settings, or all four CDP categories are explicitly
              disabled, no telemetry is configured on the pool. Only applied to newly-warmed
              browsers.

          timeout_seconds: Default idle timeout in seconds for browsers acquired from this pool before they
              are destroyed. Defaults to 600 seconds. Minimum 10, maximum 259200 (72 hours).

          viewport: Initial browser window size in pixels with optional refresh rate.

              For Linux browsers: If omitted, image defaults apply (1920x1080@25). For GPU
              images, the default is 1920x1080@60. Arbitrary viewport dimensions and refresh
              rates are accepted. Known-good presets include: 2560x1440@10, 1920x1080@25,
              1920x1200@25, 1440x900@25, 1280x800@60, 1024x768@60, 1200x800@60, 768x1024@60,
              390x844@60. For GPU images, recommended presets use one of these resolutions
              with refresh rates 60, 30, 25, or 10: 800x600, 960x720, 1024x576, 1024x768,
              1152x648, 1200x800, 1280x720, 1368x768, 1440x900, 1600x900, 1920x1080,
              1920x1200, 390x844, 360x250, 768x1024, 800x1600. Viewports outside this list may
              exhibit unstable live view or recording behavior. If refresh_rate is not
              provided, it will be automatically determined based on the resolution (higher
              resolutions use lower refresh rates to keep bandwidth reasonable).

              macOS browsers do not accept arbitrary dimensions or refresh rates. The virtual
              display supports only these sizes at 60 Hz: 800x520, 800x600, 1024x666,
              1024x768, 1280x832, 1280x960, 1344x872, 1344x1008, 1512x982, 1600x1040,
              1600x1200, 1920x1246, 2048x1330, 3024x1964. If refresh_rate is omitted, it
              defaults to 60 Hz on both create and update.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/browser_pools",
            body=maybe_transform(
                {
                    "size": size,
                    "captcha_solver": captcha_solver,
                    "challenge_handling": challenge_handling,
                    "chrome_policy": chrome_policy,
                    "extensions": extensions,
                    "fill_rate_per_minute": fill_rate_per_minute,
                    "headless": headless,
                    "kiosk_mode": kiosk_mode,
                    "memory": memory,
                    "name": name,
                    "network": network,
                    "profile": profile,
                    "proxy": proxy,
                    "proxy_id": proxy_id,
                    "refresh_on_profile_update": refresh_on_profile_update,
                    "region": region,
                    "standby_idle_timeout_seconds": standby_idle_timeout_seconds,
                    "start_replay": start_replay,
                    "start_url": start_url,
                    "stealth": stealth,
                    "telemetry": telemetry,
                    "timeout_seconds": timeout_seconds,
                    "viewport": viewport,
                },
                browser_pool_create_params.BrowserPoolCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserPool,
        )

    def retrieve(
        self,
        id_or_name: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BrowserPool:
        """
        Retrieve details for a single browser pool by its ID or name.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return self._get(
            path_template("/browser_pools/{id_or_name}", id_or_name=id_or_name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BrowserPool,
        )

    def update(
        self,
        id_or_name: str,
        *,
        captcha_solver: BrowserCaptchaSolverParam | Omit = omit,
        challenge_handling: BrowserChallengeHandlingParam | Omit = omit,
        chrome_policy: Dict[str, object] | Omit = omit,
        discard_all_idle: bool | Omit = omit,
        expected_network: BrowserNetworkConfigParam | Omit = omit,
        extensions: Iterable[BrowserExtension] | Omit = omit,
        fill_rate_per_minute: int | Omit = omit,
        headless: bool | Omit = omit,
        kiosk_mode: bool | Omit = omit,
        memory: Literal["1GiB", "2GiB", "4GiB", "8GiB", "16GiB"] | Omit = omit,
        name: str | Omit = omit,
        network: BrowserNetworkConfigParam | Omit = omit,
        profile: browser_pool_update_params.Profile | Omit = omit,
        proxy: BrowserProxyConfigParam | Omit = omit,
        proxy_id: str | Omit = omit,
        refresh_on_profile_update: bool | Omit = omit,
        size: int | Omit = omit,
        standby_idle_timeout_seconds: int | Omit = omit,
        start_replay: bool | Omit = omit,
        start_url: str | Omit = omit,
        stealth: bool | Omit = omit,
        telemetry: Optional[browser_pool_update_params.Telemetry] | Omit = omit,
        timeout_seconds: int | Omit = omit,
        viewport: BrowserViewport | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BrowserPool:
        """Updates the configuration used to create browsers in the pool.

        As with creation,
        save_changes on the pool profile is ignored (not rejected); pooled browsers
        never persist changes back to the profile. To clear the profile reference, send
        `profile: { "id": "" }`. Clearing the profile also disables
        `refresh_on_profile_update`.

        Args:
          captcha_solver: Deprecated alias of challenge_handling. Cannot be combined with a different
              challenge_handling value.

          challenge_handling: If provided, replaces whether browsers in this pool automatically handle
              challenges such as CAPTCHAs. Enabling it on a pool with direct egress keeps
              direct egress unless proxy, proxy_id, or stealth=true is also set.

          chrome_policy: If provided, replaces the custom Chrome enterprise policy overrides applied to
              all browsers in this pool. Empty object clears any previously-set policy. Keys
              are Chrome enterprise policy names; values must match their expected types.
              Blocked: kernel-managed policies (extensions, proxy, CDP/automation). See
              https://chromeenterprise.google/policies/ The serialized JSON payload is capped
              at 5 MiB.

          discard_all_idle: Whether to discard all idle browsers and rebuild them immediately with the new
              configuration. Defaults to false. Only browsers that are idle when the update
              runs are rebuilt. A browser that is in use during the update keeps its original
              configuration, except that its allowlist is reset to the current pool baseline
              on release or the browser is replaced. For other configuration fields, if it is
              later released with `reuse: true` it returns to the pool with that stale
              configuration until it is discarded (by this flag on a later update, or by
              flushing the pool).

          expected_network: Optional optimistic concurrency precondition. Send the network configuration
              from the last pool response, or {} when it has no network configuration. The
              entire update is rejected with 409 stale_network if the saved network differs,
              checked atomically with the write. Omit for unconditional updates. Explicit
              empty lists differ from omitted lists; route targets must match the saved
              references (resolved IDs, not equivalent proxy names).

          extensions: If provided, replaces the extension list. Empty array clears all
              previously-selected extensions. Omit this field to leave extensions unchanged.

          fill_rate_per_minute: If provided, replaces the percentage of the pool to fill per minute. The cap is
              25 for most organizations but can be raised per-organization, so only the lower
              bound is enforced here.

          headless: If provided, replaces whether browsers launch using a headless image.

          kiosk_mode: If provided, replaces whether browsers launch in kiosk mode.

          memory: Memory requested for newly-warmed browsers in this pool: 1GiB, 2GiB, or 4GiB for
              headless, 8GiB or 16GiB for headful. Existing browsers retain their original
              allocation. Use discard_all_idle to replace idle browsers.

          name: If provided, replaces the pool name. Empty string is a no-op; the pool name
              cannot be cleared or reset to empty once assigned.

          network: If provided, replaces the pool's network configuration. Omit to leave the
              existing configuration unchanged; an empty object ({}) removes it, while
              network: {private_hosts: []} or network: {proxy_routes: []} sets an explicit
              empty list; allowed_hosts must be non-empty when supplied. Egress allowlists and
              proxy routes require proxy-v3; the pool will not provision browsers through
              Envoy if proxy-v3 is unavailable. Changing allowed_hosts automatically replaces
              idle browsers. Leased browsers retain their allowlist until release, when it is
              reset to the current pool baseline or the browser is replaced if it cannot
              safely receive that baseline. Stale browsers cannot be acquired. Other network
              fields only apply to browsers created after the update; existing browsers keep
              those fields until discarded (see discard_all_idle).

          profile: Profile configuration for browsers in a pool. Provide either id or name.
              Profiles must be created beforehand. Unlike single browser sessions, pools load
              the profile read-only and never persist changes back to it, so save_changes is
              omitted here. Any save_changes value sent on a pool profile is silently ignored
              rather than rejected.

          proxy: Proxy configuration to apply to browsers warmed after the update. Provide
              exactly one of mode, id, or name. Omit to leave the current configuration
              unchanged. Cannot be combined with proxy_id. Set mode to direct to switch to
              direct egress. Set mode to auto to use Kernel's default stealth proxy for a pool
              with challenge handling enabled, or direct egress otherwise. Updating proxy does
              not change challenge handling behavior.

          proxy_id: Empty string clears the previously-selected proxy. Omit this field to leave the
              proxy unchanged. Cannot be combined with proxy. Deprecated in favor of proxy.

          refresh_on_profile_update: If provided, replaces whether idle browsers are flushed when the profile the
              pool uses is updated. When the pool's profile reference is changed (including
              newly attached) and this field is omitted, it defaults to true. Re-sending the
              same profile reference leaves this setting unchanged. Clearing the profile also
              disables this setting. Requires a profile to be set on the pool.

          size: If provided, replaces the number of browsers to maintain in the pool. The
              maximum size is determined by your organization's pooled sessions limit (the sum
              of all pool sizes cannot exceed your limit).

          standby_idle_timeout_seconds: If provided, replaces the standby idle timeout for browsers in this pool.
              Minimum 10, maximum 300. Applies to browsers acquired after the update.

          start_replay: If provided, replaces whether replay recording starts automatically for future
              acquired browsers.

          start_url: If provided, replaces the URL to navigate to when a new browser is warmed into
              the pool. Empty string clears the previously-set URL. Omit this field to leave
              it unchanged.

          stealth: If provided, replaces whether browsers launch in stealth mode. stealth=true
              without proxy or proxy_id moves a pool on direct egress to Kernel's default
              stealth proxy. Cannot be combined with challenge_handling.enabled=false.
              Deprecated in favor of challenge_handling and proxy.

          telemetry: If provided, updates the pool's telemetry configuration. Omit, set to null, or
              set to an empty object ({}) to leave the existing configuration unchanged. Set
              enabled to true to enable capture using the default set. Set enabled to false to
              clear the pool's telemetry. Provide browser category settings for per-category
              updates, merged onto the pool's current configuration. Only applied to browsers
              warmed after the update; browsers already in the pool keep their configuration
              until discarded.

          timeout_seconds: If provided, replaces the default idle timeout in seconds for browsers acquired
              from this pool before they are destroyed. Minimum 10, maximum 259200 (72 hours).

          viewport: Initial browser window size in pixels with optional refresh rate.

              For Linux browsers: If omitted, image defaults apply (1920x1080@25). For GPU
              images, the default is 1920x1080@60. Arbitrary viewport dimensions and refresh
              rates are accepted. Known-good presets include: 2560x1440@10, 1920x1080@25,
              1920x1200@25, 1440x900@25, 1280x800@60, 1024x768@60, 1200x800@60, 768x1024@60,
              390x844@60. For GPU images, recommended presets use one of these resolutions
              with refresh rates 60, 30, 25, or 10: 800x600, 960x720, 1024x576, 1024x768,
              1152x648, 1200x800, 1280x720, 1368x768, 1440x900, 1600x900, 1920x1080,
              1920x1200, 390x844, 360x250, 768x1024, 800x1600. Viewports outside this list may
              exhibit unstable live view or recording behavior. If refresh_rate is not
              provided, it will be automatically determined based on the resolution (higher
              resolutions use lower refresh rates to keep bandwidth reasonable).

              macOS browsers do not accept arbitrary dimensions or refresh rates. The virtual
              display supports only these sizes at 60 Hz: 800x520, 800x600, 1024x666,
              1024x768, 1280x832, 1280x960, 1344x872, 1344x1008, 1512x982, 1600x1040,
              1600x1200, 1920x1246, 2048x1330, 3024x1964. If refresh_rate is omitted, it
              defaults to 60 Hz on both create and update.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return self._patch(
            path_template("/browser_pools/{id_or_name}", id_or_name=id_or_name),
            body=maybe_transform(
                {
                    "captcha_solver": captcha_solver,
                    "challenge_handling": challenge_handling,
                    "chrome_policy": chrome_policy,
                    "discard_all_idle": discard_all_idle,
                    "expected_network": expected_network,
                    "extensions": extensions,
                    "fill_rate_per_minute": fill_rate_per_minute,
                    "headless": headless,
                    "kiosk_mode": kiosk_mode,
                    "memory": memory,
                    "name": name,
                    "network": network,
                    "profile": profile,
                    "proxy": proxy,
                    "proxy_id": proxy_id,
                    "refresh_on_profile_update": refresh_on_profile_update,
                    "size": size,
                    "standby_idle_timeout_seconds": standby_idle_timeout_seconds,
                    "start_replay": start_replay,
                    "start_url": start_url,
                    "stealth": stealth,
                    "telemetry": telemetry,
                    "timeout_seconds": timeout_seconds,
                    "viewport": viewport,
                },
                browser_pool_update_params.BrowserPoolUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserPool,
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        name: str | Omit = omit,
        offset: int | Omit = omit,
        query: str | Omit = omit,
        region: Literal["us-east", "us-west", "eu-west", "ap-southeast"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncOffsetPagination[BrowserPool]:
        """
        List browser pools in the resolved project.

        Args:
          limit: Limit the number of browser pools to return.

          name: Exact-match filter on browser pool name using the database collation. In
              production, matching is case- and accent-insensitive. During the default-project
              migration, unscoped requests prefer a concrete default-project browser pool over
              a legacy unscoped browser pool with the same name.

          offset: Offset the number of browser pools to return.

          query: Case-insensitive substring match against browser pool name. IDs match by exact
              value.

          region: Filter pools by geographic region. Omit to list pools in all regions.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/browser_pools",
            page=SyncOffsetPagination[BrowserPool],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "name": name,
                        "offset": offset,
                        "query": query,
                        "region": region,
                    },
                    browser_pool_list_params.BrowserPoolListParams,
                ),
            ),
            model=BrowserPool,
        )

    def delete(
        self,
        id_or_name: str,
        *,
        force: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """Delete a browser pool and all browsers in it.

        By default, deletion is blocked if
        browsers are currently leased. Use force=true to terminate leased browsers.

        Args:
          force: If true, force delete even if browsers are currently leased. Leased browsers
              will be terminated.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/browser_pools/{id_or_name}", id_or_name=id_or_name),
            body=maybe_transform({"force": force}, browser_pool_delete_params.BrowserPoolDeleteParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def acquire(
        self,
        id_or_name: str,
        *,
        acquire_timeout_seconds: int | Omit = omit,
        location: BrowserLocationRequestParam | Omit = omit,
        name: str | Omit = omit,
        profile: BrowserProfile | Omit = omit,
        start_replay: bool | Omit = omit,
        start_url: str | Omit = omit,
        tags: TagsParam | Omit = omit,
        telemetry: Optional[browser_pool_acquire_params.Telemetry] | Omit = omit,
        vaults: Iterable[VaultReferenceParam] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Optional[BrowserPoolAcquireResponse]:
        """Long-polling endpoint to acquire a browser from the pool.

        Returns immediately
        when a browser is available, or returns 204 No Content when the poll times out.
        The client should retry the request to continue waiting for a browser. The
        acquired browser will use the pool's timeout_seconds for its idle timeout.

        Requesting a profile returns 409 with code `profile_storage_unavailable` if the
        profile is stored in the organization's own storage bucket and that storage is
        paused or was removed (no browser is leased when the unavailable storage is
        found before one is taken), or Kernel can't reach it, or the object there
        doesn't start with a profile archive's header or is larger than 4 GiB.

        Args:
          acquire_timeout_seconds: Maximum number of seconds to wait for a browser to be available. Defaults to the
              calculated time it would take to fill the pool at the currently configured fill
              rate.

          location: Optional timezone and locale overrides to apply before returning the acquired
              browser. Each omitted field keeps the browser's current location (the pool
              proxy's configured geography when available, otherwise the browser region
              default). Like viewport and cookies, a browser released back to the pool with
              reuse keeps its location.

          name: Optional human-readable name for the acquired browser session, used to find it
              later in the dashboard. Must be unique among active sessions within the pool's
              project. Applies to this lease only and is cleared when the browser is released
              back to the pool.

          profile: Profile selection for the browser session. Provide either id or name. If
              specified, the matching profile will be loaded into the browser session.
              Profiles must be created beforehand.

          start_replay: Start replay recording immediately for the acquired browser. Omit to use the
              pool's configured default.

          start_url: Optional URL to navigate the acquired browser to. Overrides the pool's start_url
              for this acquire only. Best-effort: failures to navigate do not fail the
              acquire.

          tags: Optional user-defined key-value tags for the acquired browser session, used to
              find and group sessions later. Applies to this lease only and are cleared when
              the browser is released back to the pool. Up to 50 pairs.

          telemetry: Telemetry override for the acquired browser, applied to this lease only. Merges
              onto the browser's current (pool-inherited) telemetry using the same
              per-category semantics as PATCH /browsers: provided categories override the
              current configuration, omitted categories are inherited. Set enabled to true to
              resolve the config fresh from the default set, or enabled to false to stop
              capture. When the browser is released back to the pool with reuse, its telemetry
              is reset to the pool's baseline, so the override does not carry over to the next
              lease.

          vaults: Project-scoped vaults to link to the acquired browser session. Links are
              immutable for the rest of the lease. A browser acquired with vaults is destroyed
              and replaced on release instead of being reused, so vault-filled state cannot
              leak into another lease.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return self._post(
            path_template("/browser_pools/{id_or_name}/acquire", id_or_name=id_or_name),
            body=maybe_transform(
                {
                    "acquire_timeout_seconds": acquire_timeout_seconds,
                    "location": location,
                    "name": name,
                    "profile": profile,
                    "start_replay": start_replay,
                    "start_url": start_url,
                    "tags": tags,
                    "telemetry": telemetry,
                    "vaults": vaults,
                },
                browser_pool_acquire_params.BrowserPoolAcquireParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserPoolAcquireResponse,
        )

    def flush(
        self,
        id_or_name: str,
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
        Destroys all idle browsers in the pool; leased browsers are not affected.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/browser_pools/{id_or_name}/flush", id_or_name=id_or_name),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def release(
        self,
        id_or_name: str,
        *,
        session_id: str,
        reuse: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Release a browser back to the pool, optionally recreating the browser instance.

        Args:
          session_id: Browser session ID to release back to the pool

          reuse: Whether to reuse the browser instance or destroy it and create a new one.
              Defaults to true. A reused browser keeps the configuration it was created with,
              so it does not pick up pool configuration changes made while it was in use.
              Release with `reuse: false`, or flush the pool afterward, to rebuild it with the
              current configuration. Browsers loaded with an acquire-time profile or linked to
              vaults are always destroyed and replaced, even when reuse is true.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/browser_pools/{id_or_name}/release", id_or_name=id_or_name),
            body=maybe_transform(
                {
                    "session_id": session_id,
                    "reuse": reuse,
                },
                browser_pool_release_params.BrowserPoolReleaseParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )


class AsyncBrowserPoolsResource(AsyncAPIResource):
    """Create and manage browser pools for acquiring and releasing browsers."""

    @cached_property
    def with_raw_response(self) -> AsyncBrowserPoolsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncBrowserPoolsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncBrowserPoolsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#with_streaming_response
        """
        return AsyncBrowserPoolsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        size: int,
        captcha_solver: BrowserCaptchaSolverParam | Omit = omit,
        challenge_handling: BrowserChallengeHandlingParam | Omit = omit,
        chrome_policy: Dict[str, object] | Omit = omit,
        extensions: Iterable[BrowserExtension] | Omit = omit,
        fill_rate_per_minute: int | Omit = omit,
        headless: bool | Omit = omit,
        kiosk_mode: bool | Omit = omit,
        memory: BrowserMemoryRequest | Omit = omit,
        name: str | Omit = omit,
        network: BrowserNetworkConfigParam | Omit = omit,
        profile: browser_pool_create_params.Profile | Omit = omit,
        proxy: BrowserProxyConfigParam | Omit = omit,
        proxy_id: str | Omit = omit,
        refresh_on_profile_update: bool | Omit = omit,
        region: Literal["us-east", "us-west", "eu-west", "ap-southeast"] | Omit = omit,
        standby_idle_timeout_seconds: int | Omit = omit,
        start_replay: bool | Omit = omit,
        start_url: str | Omit = omit,
        stealth: bool | Omit = omit,
        telemetry: Optional[browser_pool_create_params.Telemetry] | Omit = omit,
        timeout_seconds: int | Omit = omit,
        viewport: BrowserViewport | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BrowserPool:
        """Create a new browser pool with the specified configuration and size.

        Pooled
        browsers load their profile read-only: any save_changes on the profile is
        ignored (not rejected), so pooled browsers never persist changes back to the
        profile.

        Args:
          size: Number of browsers to maintain in the pool. The maximum size is determined by
              your organization's pooled sessions limit (the sum of all pool sizes cannot
              exceed your limit).

          captcha_solver: Deprecated alias of challenge_handling. Cannot be combined with a different
              challenge_handling value.

          challenge_handling: Automatic challenge handling, including CAPTCHA solving, for browsers in this
              pool. Disabled by default. Enabling it does not select a proxy: when proxy and
              proxy_id are omitted, browsers use direct egress unless stealth=true. Set
              proxy.mode=auto for Kernel's default stealth proxy.

          chrome_policy: Custom Chrome enterprise policy overrides applied to all browsers in this pool.
              Keys are Chrome enterprise policy names; values must match their expected types.
              Blocked: kernel-managed policies (extensions, proxy, CDP/automation). See
              https://chromeenterprise.google/policies/ The serialized JSON payload is capped
              at 5 MiB.

          extensions: List of browser extensions to load into the session. Provide each by id or name.

          fill_rate_per_minute: Percentage of the pool to fill per minute. Defaults to 25. The cap is 25 for
              most organizations but can be raised per-organization, so only the lower bound
              is enforced here.

          headless: If true, launches the browser using a headless image. Defaults to false.

          kiosk_mode: If true, launches the browser in kiosk mode to hide address bar and tabs in live
              view. Defaults to false.

          memory: Memory for browsers in this pool. Headless: 1GiB (default), 2GiB, or 4GiB.
              Headful: 8GiB (default) or 16GiB.

          name: Optional name for the browser pool. Must be unique within the project.

          network: Network configuration applied to browsers in this pool. Egress allowlists and
              proxy routes require proxy-v3; the pool will not provision browsers through
              Envoy if proxy-v3 is unavailable.

          profile: Profile configuration for browsers in a pool. Provide either id or name.
              Profiles must be created beforehand. Unlike single browser sessions, pools load
              the profile read-only and never persist changes back to it, so save_changes is
              omitted here. Any save_changes value sent on a pool profile is silently ignored
              rather than rejected.

          proxy: Proxy configuration for browsers in this pool. Provide exactly one of mode, id,
              or name. Cannot be combined with proxy_id. Omit to use direct egress, or
              Kernel's default stealth proxy when stealth=true. Set mode to direct to force
              direct egress. Set mode to auto to use Kernel's default stealth proxy when
              challenge_handling.enabled=true, or direct egress otherwise. Select id or name
              to use that proxy. Proxy selection does not change challenge handling behavior.

          proxy_id: Optional proxy to associate to browsers in this pool. Must reference a proxy in
              the same project as the pool. Cannot be combined with proxy. Deprecated in favor
              of proxy.

          refresh_on_profile_update: When true, flush idle browsers when the profile the pool uses is updated, so
              pool browsers pick up the latest profile data. When a profile is provided during
              creation, this defaults to true. Requires a profile to be set on the pool.

          region: Geographic region for the browser pool. It is fixed once the pool is created.
              Region selection requires a Start-Up or Enterprise plan, defaults to us-east
              when omitted on create.

          standby_idle_timeout_seconds: Seconds a browser acquired from this pool waits after its last connection closes
              before entering standby. Defaults to the platform default when omitted. Minimum
              10, maximum 300. Idle browsers in the pool use the platform default, and a
              released browser returns to it. An acquired browser can override the pool's
              value with PATCH /browsers/{id_or_name}.

          start_replay: Start replay recording automatically when a browser is acquired from this pool.

          start_url: Optional URL to navigate to when a new browser is warmed into the pool.
              Best-effort: failures to navigate do not fail pool fill. Only applied to
              newly-warmed browsers; browsers reused via release/acquire keep whatever URL the
              previous lease left them on. Accepts any URL Chromium can resolve, including
              chrome:// pages.

          stealth: If true, enables challenge handling and, when proxy and proxy_id are omitted,
              uses Kernel's default stealth proxy. Defaults to false. Cannot be combined with
              challenge_handling.enabled=false. Deprecated in favor of challenge_handling and
              proxy.

          telemetry: Telemetry configuration applied to browsers warmed into this pool. Set enabled
              to true to start capture using the default set, or provide browser category
              settings. If omitted, null, set to an empty object ({}), set to enabled: false
              without browser category settings, or all four CDP categories are explicitly
              disabled, no telemetry is configured on the pool. Only applied to newly-warmed
              browsers.

          timeout_seconds: Default idle timeout in seconds for browsers acquired from this pool before they
              are destroyed. Defaults to 600 seconds. Minimum 10, maximum 259200 (72 hours).

          viewport: Initial browser window size in pixels with optional refresh rate.

              For Linux browsers: If omitted, image defaults apply (1920x1080@25). For GPU
              images, the default is 1920x1080@60. Arbitrary viewport dimensions and refresh
              rates are accepted. Known-good presets include: 2560x1440@10, 1920x1080@25,
              1920x1200@25, 1440x900@25, 1280x800@60, 1024x768@60, 1200x800@60, 768x1024@60,
              390x844@60. For GPU images, recommended presets use one of these resolutions
              with refresh rates 60, 30, 25, or 10: 800x600, 960x720, 1024x576, 1024x768,
              1152x648, 1200x800, 1280x720, 1368x768, 1440x900, 1600x900, 1920x1080,
              1920x1200, 390x844, 360x250, 768x1024, 800x1600. Viewports outside this list may
              exhibit unstable live view or recording behavior. If refresh_rate is not
              provided, it will be automatically determined based on the resolution (higher
              resolutions use lower refresh rates to keep bandwidth reasonable).

              macOS browsers do not accept arbitrary dimensions or refresh rates. The virtual
              display supports only these sizes at 60 Hz: 800x520, 800x600, 1024x666,
              1024x768, 1280x832, 1280x960, 1344x872, 1344x1008, 1512x982, 1600x1040,
              1600x1200, 1920x1246, 2048x1330, 3024x1964. If refresh_rate is omitted, it
              defaults to 60 Hz on both create and update.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/browser_pools",
            body=await async_maybe_transform(
                {
                    "size": size,
                    "captcha_solver": captcha_solver,
                    "challenge_handling": challenge_handling,
                    "chrome_policy": chrome_policy,
                    "extensions": extensions,
                    "fill_rate_per_minute": fill_rate_per_minute,
                    "headless": headless,
                    "kiosk_mode": kiosk_mode,
                    "memory": memory,
                    "name": name,
                    "network": network,
                    "profile": profile,
                    "proxy": proxy,
                    "proxy_id": proxy_id,
                    "refresh_on_profile_update": refresh_on_profile_update,
                    "region": region,
                    "standby_idle_timeout_seconds": standby_idle_timeout_seconds,
                    "start_replay": start_replay,
                    "start_url": start_url,
                    "stealth": stealth,
                    "telemetry": telemetry,
                    "timeout_seconds": timeout_seconds,
                    "viewport": viewport,
                },
                browser_pool_create_params.BrowserPoolCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserPool,
        )

    async def retrieve(
        self,
        id_or_name: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BrowserPool:
        """
        Retrieve details for a single browser pool by its ID or name.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return await self._get(
            path_template("/browser_pools/{id_or_name}", id_or_name=id_or_name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BrowserPool,
        )

    async def update(
        self,
        id_or_name: str,
        *,
        captcha_solver: BrowserCaptchaSolverParam | Omit = omit,
        challenge_handling: BrowserChallengeHandlingParam | Omit = omit,
        chrome_policy: Dict[str, object] | Omit = omit,
        discard_all_idle: bool | Omit = omit,
        expected_network: BrowserNetworkConfigParam | Omit = omit,
        extensions: Iterable[BrowserExtension] | Omit = omit,
        fill_rate_per_minute: int | Omit = omit,
        headless: bool | Omit = omit,
        kiosk_mode: bool | Omit = omit,
        memory: Literal["1GiB", "2GiB", "4GiB", "8GiB", "16GiB"] | Omit = omit,
        name: str | Omit = omit,
        network: BrowserNetworkConfigParam | Omit = omit,
        profile: browser_pool_update_params.Profile | Omit = omit,
        proxy: BrowserProxyConfigParam | Omit = omit,
        proxy_id: str | Omit = omit,
        refresh_on_profile_update: bool | Omit = omit,
        size: int | Omit = omit,
        standby_idle_timeout_seconds: int | Omit = omit,
        start_replay: bool | Omit = omit,
        start_url: str | Omit = omit,
        stealth: bool | Omit = omit,
        telemetry: Optional[browser_pool_update_params.Telemetry] | Omit = omit,
        timeout_seconds: int | Omit = omit,
        viewport: BrowserViewport | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BrowserPool:
        """Updates the configuration used to create browsers in the pool.

        As with creation,
        save_changes on the pool profile is ignored (not rejected); pooled browsers
        never persist changes back to the profile. To clear the profile reference, send
        `profile: { "id": "" }`. Clearing the profile also disables
        `refresh_on_profile_update`.

        Args:
          captcha_solver: Deprecated alias of challenge_handling. Cannot be combined with a different
              challenge_handling value.

          challenge_handling: If provided, replaces whether browsers in this pool automatically handle
              challenges such as CAPTCHAs. Enabling it on a pool with direct egress keeps
              direct egress unless proxy, proxy_id, or stealth=true is also set.

          chrome_policy: If provided, replaces the custom Chrome enterprise policy overrides applied to
              all browsers in this pool. Empty object clears any previously-set policy. Keys
              are Chrome enterprise policy names; values must match their expected types.
              Blocked: kernel-managed policies (extensions, proxy, CDP/automation). See
              https://chromeenterprise.google/policies/ The serialized JSON payload is capped
              at 5 MiB.

          discard_all_idle: Whether to discard all idle browsers and rebuild them immediately with the new
              configuration. Defaults to false. Only browsers that are idle when the update
              runs are rebuilt. A browser that is in use during the update keeps its original
              configuration, except that its allowlist is reset to the current pool baseline
              on release or the browser is replaced. For other configuration fields, if it is
              later released with `reuse: true` it returns to the pool with that stale
              configuration until it is discarded (by this flag on a later update, or by
              flushing the pool).

          expected_network: Optional optimistic concurrency precondition. Send the network configuration
              from the last pool response, or {} when it has no network configuration. The
              entire update is rejected with 409 stale_network if the saved network differs,
              checked atomically with the write. Omit for unconditional updates. Explicit
              empty lists differ from omitted lists; route targets must match the saved
              references (resolved IDs, not equivalent proxy names).

          extensions: If provided, replaces the extension list. Empty array clears all
              previously-selected extensions. Omit this field to leave extensions unchanged.

          fill_rate_per_minute: If provided, replaces the percentage of the pool to fill per minute. The cap is
              25 for most organizations but can be raised per-organization, so only the lower
              bound is enforced here.

          headless: If provided, replaces whether browsers launch using a headless image.

          kiosk_mode: If provided, replaces whether browsers launch in kiosk mode.

          memory: Memory requested for newly-warmed browsers in this pool: 1GiB, 2GiB, or 4GiB for
              headless, 8GiB or 16GiB for headful. Existing browsers retain their original
              allocation. Use discard_all_idle to replace idle browsers.

          name: If provided, replaces the pool name. Empty string is a no-op; the pool name
              cannot be cleared or reset to empty once assigned.

          network: If provided, replaces the pool's network configuration. Omit to leave the
              existing configuration unchanged; an empty object ({}) removes it, while
              network: {private_hosts: []} or network: {proxy_routes: []} sets an explicit
              empty list; allowed_hosts must be non-empty when supplied. Egress allowlists and
              proxy routes require proxy-v3; the pool will not provision browsers through
              Envoy if proxy-v3 is unavailable. Changing allowed_hosts automatically replaces
              idle browsers. Leased browsers retain their allowlist until release, when it is
              reset to the current pool baseline or the browser is replaced if it cannot
              safely receive that baseline. Stale browsers cannot be acquired. Other network
              fields only apply to browsers created after the update; existing browsers keep
              those fields until discarded (see discard_all_idle).

          profile: Profile configuration for browsers in a pool. Provide either id or name.
              Profiles must be created beforehand. Unlike single browser sessions, pools load
              the profile read-only and never persist changes back to it, so save_changes is
              omitted here. Any save_changes value sent on a pool profile is silently ignored
              rather than rejected.

          proxy: Proxy configuration to apply to browsers warmed after the update. Provide
              exactly one of mode, id, or name. Omit to leave the current configuration
              unchanged. Cannot be combined with proxy_id. Set mode to direct to switch to
              direct egress. Set mode to auto to use Kernel's default stealth proxy for a pool
              with challenge handling enabled, or direct egress otherwise. Updating proxy does
              not change challenge handling behavior.

          proxy_id: Empty string clears the previously-selected proxy. Omit this field to leave the
              proxy unchanged. Cannot be combined with proxy. Deprecated in favor of proxy.

          refresh_on_profile_update: If provided, replaces whether idle browsers are flushed when the profile the
              pool uses is updated. When the pool's profile reference is changed (including
              newly attached) and this field is omitted, it defaults to true. Re-sending the
              same profile reference leaves this setting unchanged. Clearing the profile also
              disables this setting. Requires a profile to be set on the pool.

          size: If provided, replaces the number of browsers to maintain in the pool. The
              maximum size is determined by your organization's pooled sessions limit (the sum
              of all pool sizes cannot exceed your limit).

          standby_idle_timeout_seconds: If provided, replaces the standby idle timeout for browsers in this pool.
              Minimum 10, maximum 300. Applies to browsers acquired after the update.

          start_replay: If provided, replaces whether replay recording starts automatically for future
              acquired browsers.

          start_url: If provided, replaces the URL to navigate to when a new browser is warmed into
              the pool. Empty string clears the previously-set URL. Omit this field to leave
              it unchanged.

          stealth: If provided, replaces whether browsers launch in stealth mode. stealth=true
              without proxy or proxy_id moves a pool on direct egress to Kernel's default
              stealth proxy. Cannot be combined with challenge_handling.enabled=false.
              Deprecated in favor of challenge_handling and proxy.

          telemetry: If provided, updates the pool's telemetry configuration. Omit, set to null, or
              set to an empty object ({}) to leave the existing configuration unchanged. Set
              enabled to true to enable capture using the default set. Set enabled to false to
              clear the pool's telemetry. Provide browser category settings for per-category
              updates, merged onto the pool's current configuration. Only applied to browsers
              warmed after the update; browsers already in the pool keep their configuration
              until discarded.

          timeout_seconds: If provided, replaces the default idle timeout in seconds for browsers acquired
              from this pool before they are destroyed. Minimum 10, maximum 259200 (72 hours).

          viewport: Initial browser window size in pixels with optional refresh rate.

              For Linux browsers: If omitted, image defaults apply (1920x1080@25). For GPU
              images, the default is 1920x1080@60. Arbitrary viewport dimensions and refresh
              rates are accepted. Known-good presets include: 2560x1440@10, 1920x1080@25,
              1920x1200@25, 1440x900@25, 1280x800@60, 1024x768@60, 1200x800@60, 768x1024@60,
              390x844@60. For GPU images, recommended presets use one of these resolutions
              with refresh rates 60, 30, 25, or 10: 800x600, 960x720, 1024x576, 1024x768,
              1152x648, 1200x800, 1280x720, 1368x768, 1440x900, 1600x900, 1920x1080,
              1920x1200, 390x844, 360x250, 768x1024, 800x1600. Viewports outside this list may
              exhibit unstable live view or recording behavior. If refresh_rate is not
              provided, it will be automatically determined based on the resolution (higher
              resolutions use lower refresh rates to keep bandwidth reasonable).

              macOS browsers do not accept arbitrary dimensions or refresh rates. The virtual
              display supports only these sizes at 60 Hz: 800x520, 800x600, 1024x666,
              1024x768, 1280x832, 1280x960, 1344x872, 1344x1008, 1512x982, 1600x1040,
              1600x1200, 1920x1246, 2048x1330, 3024x1964. If refresh_rate is omitted, it
              defaults to 60 Hz on both create and update.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return await self._patch(
            path_template("/browser_pools/{id_or_name}", id_or_name=id_or_name),
            body=await async_maybe_transform(
                {
                    "captcha_solver": captcha_solver,
                    "challenge_handling": challenge_handling,
                    "chrome_policy": chrome_policy,
                    "discard_all_idle": discard_all_idle,
                    "expected_network": expected_network,
                    "extensions": extensions,
                    "fill_rate_per_minute": fill_rate_per_minute,
                    "headless": headless,
                    "kiosk_mode": kiosk_mode,
                    "memory": memory,
                    "name": name,
                    "network": network,
                    "profile": profile,
                    "proxy": proxy,
                    "proxy_id": proxy_id,
                    "refresh_on_profile_update": refresh_on_profile_update,
                    "size": size,
                    "standby_idle_timeout_seconds": standby_idle_timeout_seconds,
                    "start_replay": start_replay,
                    "start_url": start_url,
                    "stealth": stealth,
                    "telemetry": telemetry,
                    "timeout_seconds": timeout_seconds,
                    "viewport": viewport,
                },
                browser_pool_update_params.BrowserPoolUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserPool,
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        name: str | Omit = omit,
        offset: int | Omit = omit,
        query: str | Omit = omit,
        region: Literal["us-east", "us-west", "eu-west", "ap-southeast"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[BrowserPool, AsyncOffsetPagination[BrowserPool]]:
        """
        List browser pools in the resolved project.

        Args:
          limit: Limit the number of browser pools to return.

          name: Exact-match filter on browser pool name using the database collation. In
              production, matching is case- and accent-insensitive. During the default-project
              migration, unscoped requests prefer a concrete default-project browser pool over
              a legacy unscoped browser pool with the same name.

          offset: Offset the number of browser pools to return.

          query: Case-insensitive substring match against browser pool name. IDs match by exact
              value.

          region: Filter pools by geographic region. Omit to list pools in all regions.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/browser_pools",
            page=AsyncOffsetPagination[BrowserPool],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "name": name,
                        "offset": offset,
                        "query": query,
                        "region": region,
                    },
                    browser_pool_list_params.BrowserPoolListParams,
                ),
            ),
            model=BrowserPool,
        )

    async def delete(
        self,
        id_or_name: str,
        *,
        force: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """Delete a browser pool and all browsers in it.

        By default, deletion is blocked if
        browsers are currently leased. Use force=true to terminate leased browsers.

        Args:
          force: If true, force delete even if browsers are currently leased. Leased browsers
              will be terminated.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/browser_pools/{id_or_name}", id_or_name=id_or_name),
            body=await async_maybe_transform({"force": force}, browser_pool_delete_params.BrowserPoolDeleteParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def acquire(
        self,
        id_or_name: str,
        *,
        acquire_timeout_seconds: int | Omit = omit,
        location: BrowserLocationRequestParam | Omit = omit,
        name: str | Omit = omit,
        profile: BrowserProfile | Omit = omit,
        start_replay: bool | Omit = omit,
        start_url: str | Omit = omit,
        tags: TagsParam | Omit = omit,
        telemetry: Optional[browser_pool_acquire_params.Telemetry] | Omit = omit,
        vaults: Iterable[VaultReferenceParam] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Optional[BrowserPoolAcquireResponse]:
        """Long-polling endpoint to acquire a browser from the pool.

        Returns immediately
        when a browser is available, or returns 204 No Content when the poll times out.
        The client should retry the request to continue waiting for a browser. The
        acquired browser will use the pool's timeout_seconds for its idle timeout.

        Requesting a profile returns 409 with code `profile_storage_unavailable` if the
        profile is stored in the organization's own storage bucket and that storage is
        paused or was removed (no browser is leased when the unavailable storage is
        found before one is taken), or Kernel can't reach it, or the object there
        doesn't start with a profile archive's header or is larger than 4 GiB.

        Args:
          acquire_timeout_seconds: Maximum number of seconds to wait for a browser to be available. Defaults to the
              calculated time it would take to fill the pool at the currently configured fill
              rate.

          location: Optional timezone and locale overrides to apply before returning the acquired
              browser. Each omitted field keeps the browser's current location (the pool
              proxy's configured geography when available, otherwise the browser region
              default). Like viewport and cookies, a browser released back to the pool with
              reuse keeps its location.

          name: Optional human-readable name for the acquired browser session, used to find it
              later in the dashboard. Must be unique among active sessions within the pool's
              project. Applies to this lease only and is cleared when the browser is released
              back to the pool.

          profile: Profile selection for the browser session. Provide either id or name. If
              specified, the matching profile will be loaded into the browser session.
              Profiles must be created beforehand.

          start_replay: Start replay recording immediately for the acquired browser. Omit to use the
              pool's configured default.

          start_url: Optional URL to navigate the acquired browser to. Overrides the pool's start_url
              for this acquire only. Best-effort: failures to navigate do not fail the
              acquire.

          tags: Optional user-defined key-value tags for the acquired browser session, used to
              find and group sessions later. Applies to this lease only and are cleared when
              the browser is released back to the pool. Up to 50 pairs.

          telemetry: Telemetry override for the acquired browser, applied to this lease only. Merges
              onto the browser's current (pool-inherited) telemetry using the same
              per-category semantics as PATCH /browsers: provided categories override the
              current configuration, omitted categories are inherited. Set enabled to true to
              resolve the config fresh from the default set, or enabled to false to stop
              capture. When the browser is released back to the pool with reuse, its telemetry
              is reset to the pool's baseline, so the override does not carry over to the next
              lease.

          vaults: Project-scoped vaults to link to the acquired browser session. Links are
              immutable for the rest of the lease. A browser acquired with vaults is destroyed
              and replaced on release instead of being reused, so vault-filled state cannot
              leak into another lease.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return await self._post(
            path_template("/browser_pools/{id_or_name}/acquire", id_or_name=id_or_name),
            body=await async_maybe_transform(
                {
                    "acquire_timeout_seconds": acquire_timeout_seconds,
                    "location": location,
                    "name": name,
                    "profile": profile,
                    "start_replay": start_replay,
                    "start_url": start_url,
                    "tags": tags,
                    "telemetry": telemetry,
                    "vaults": vaults,
                },
                browser_pool_acquire_params.BrowserPoolAcquireParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserPoolAcquireResponse,
        )

    async def flush(
        self,
        id_or_name: str,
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
        Destroys all idle browsers in the pool; leased browsers are not affected.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/browser_pools/{id_or_name}/flush", id_or_name=id_or_name),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def release(
        self,
        id_or_name: str,
        *,
        session_id: str,
        reuse: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Release a browser back to the pool, optionally recreating the browser instance.

        Args:
          session_id: Browser session ID to release back to the pool

          reuse: Whether to reuse the browser instance or destroy it and create a new one.
              Defaults to true. A reused browser keeps the configuration it was created with,
              so it does not pick up pool configuration changes made while it was in use.
              Release with `reuse: false`, or flush the pool afterward, to rebuild it with the
              current configuration. Browsers loaded with an acquire-time profile or linked to
              vaults are always destroyed and replaced, even when reuse is true.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/browser_pools/{id_or_name}/release", id_or_name=id_or_name),
            body=await async_maybe_transform(
                {
                    "session_id": session_id,
                    "reuse": reuse,
                },
                browser_pool_release_params.BrowserPoolReleaseParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )


class BrowserPoolsResourceWithRawResponse:
    def __init__(self, browser_pools: BrowserPoolsResource) -> None:
        self._browser_pools = browser_pools

        self.create = to_raw_response_wrapper(
            browser_pools.create,
        )
        self.retrieve = to_raw_response_wrapper(
            browser_pools.retrieve,
        )
        self.update = to_raw_response_wrapper(
            browser_pools.update,
        )
        self.list = to_raw_response_wrapper(
            browser_pools.list,
        )
        self.delete = to_raw_response_wrapper(
            browser_pools.delete,
        )
        self.acquire = to_raw_response_wrapper(
            browser_pools.acquire,
        )
        self.flush = to_raw_response_wrapper(
            browser_pools.flush,
        )
        self.release = to_raw_response_wrapper(
            browser_pools.release,
        )


class AsyncBrowserPoolsResourceWithRawResponse:
    def __init__(self, browser_pools: AsyncBrowserPoolsResource) -> None:
        self._browser_pools = browser_pools

        self.create = async_to_raw_response_wrapper(
            browser_pools.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            browser_pools.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            browser_pools.update,
        )
        self.list = async_to_raw_response_wrapper(
            browser_pools.list,
        )
        self.delete = async_to_raw_response_wrapper(
            browser_pools.delete,
        )
        self.acquire = async_to_raw_response_wrapper(
            browser_pools.acquire,
        )
        self.flush = async_to_raw_response_wrapper(
            browser_pools.flush,
        )
        self.release = async_to_raw_response_wrapper(
            browser_pools.release,
        )


class BrowserPoolsResourceWithStreamingResponse:
    def __init__(self, browser_pools: BrowserPoolsResource) -> None:
        self._browser_pools = browser_pools

        self.create = to_streamed_response_wrapper(
            browser_pools.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            browser_pools.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            browser_pools.update,
        )
        self.list = to_streamed_response_wrapper(
            browser_pools.list,
        )
        self.delete = to_streamed_response_wrapper(
            browser_pools.delete,
        )
        self.acquire = to_streamed_response_wrapper(
            browser_pools.acquire,
        )
        self.flush = to_streamed_response_wrapper(
            browser_pools.flush,
        )
        self.release = to_streamed_response_wrapper(
            browser_pools.release,
        )


class AsyncBrowserPoolsResourceWithStreamingResponse:
    def __init__(self, browser_pools: AsyncBrowserPoolsResource) -> None:
        self._browser_pools = browser_pools

        self.create = async_to_streamed_response_wrapper(
            browser_pools.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            browser_pools.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            browser_pools.update,
        )
        self.list = async_to_streamed_response_wrapper(
            browser_pools.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            browser_pools.delete,
        )
        self.acquire = async_to_streamed_response_wrapper(
            browser_pools.acquire,
        )
        self.flush = async_to_streamed_response_wrapper(
            browser_pools.flush,
        )
        self.release = async_to_streamed_response_wrapper(
            browser_pools.release,
        )
