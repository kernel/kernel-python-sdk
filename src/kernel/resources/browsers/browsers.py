# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Mapping, Iterable, Iterator, Optional, AsyncIterator, cast
from contextlib import contextmanager, asynccontextmanager
from typing_extensions import Literal

import httpx

from .logs import (
    LogsResource,
    AsyncLogsResource,
    LogsResourceWithRawResponse,
    AsyncLogsResourceWithRawResponse,
    LogsResourceWithStreamingResponse,
    AsyncLogsResourceWithStreamingResponse,
)
from .fs.fs import (
    FsResource,
    AsyncFsResource,
    FsResourceWithRawResponse,
    AsyncFsResourceWithRawResponse,
    FsResourceWithStreamingResponse,
    AsyncFsResourceWithStreamingResponse,
)
from ...types import (
    BrowserVideoMemory,
    BrowserMemoryRequest,
    browser_curl_params,
    browser_list_params,
    browser_repl_params,
    browser_create_params,
    browser_update_params,
    browser_retrieve_params,
    browser_save_profile_params,
    browser_load_extensions_params,
)
from .process import (
    ProcessResource,
    AsyncProcessResource,
    ProcessResourceWithRawResponse,
    AsyncProcessResourceWithRawResponse,
    ProcessResourceWithStreamingResponse,
    AsyncProcessResourceWithStreamingResponse,
)
from .replays import (
    ReplaysResource,
    AsyncReplaysResource,
    ReplaysResourceWithRawResponse,
    AsyncReplaysResourceWithRawResponse,
    ReplaysResourceWithStreamingResponse,
    AsyncReplaysResourceWithStreamingResponse,
)
from ..._files import deepcopy_with_paths
from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import extract_files, path_template, maybe_transform, async_maybe_transform
from .computer import (
    ComputerResource,
    AsyncComputerResource,
    ComputerResourceWithRawResponse,
    AsyncComputerResourceWithRawResponse,
    ComputerResourceWithStreamingResponse,
    AsyncComputerResourceWithStreamingResponse,
)
from ..._compat import cached_property
from .live_view import (
    LiveViewResource,
    AsyncLiveViewResource,
    LiveViewResourceWithRawResponse,
    AsyncLiveViewResourceWithRawResponse,
    LiveViewResourceWithStreamingResponse,
    AsyncLiveViewResourceWithStreamingResponse,
)
from .telemetry import (
    TelemetryResource,
    AsyncTelemetryResource,
    TelemetryResourceWithRawResponse,
    AsyncTelemetryResourceWithRawResponse,
    TelemetryResourceWithStreamingResponse,
    AsyncTelemetryResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncPageTokenPagination, AsyncPageTokenPagination
from .webmcp.webmcp import (
    WebmcpResource,
    AsyncWebmcpResource,
    WebmcpResourceWithRawResponse,
    AsyncWebmcpResourceWithRawResponse,
    WebmcpResourceWithStreamingResponse,
    AsyncWebmcpResourceWithStreamingResponse,
)
from ..._base_client import AsyncPaginator, make_request_options
from ...types.profile import Profile
from ...types.tags_param import TagsParam
from .playwright.playwright import (
    PlaywrightResource,
    AsyncPlaywrightResource,
    PlaywrightResourceWithRawResponse,
    AsyncPlaywrightResourceWithRawResponse,
    PlaywrightResourceWithStreamingResponse,
    AsyncPlaywrightResourceWithStreamingResponse,
)
from ...types.browser_repl_result import BrowserReplResult
from ...types.browser_video_memory import BrowserVideoMemory
from ...types.browser_curl_response import BrowserCurlResponse
from ...types.browser_list_response import BrowserListResponse
from ...types.vault_reference_param import VaultReferenceParam
from ...lib.browser_routing.raw_http import (
    stream_via_browser_route,
    request_via_browser_route,
    async_stream_via_browser_route,
    async_request_via_browser_route,
)
from ...types.browser_memory_request import BrowserMemoryRequest
from ...types.browser_platform_param import BrowserPlatformParam
from ...types.browser_bandwidth_param import BrowserBandwidthParam
from ...types.browser_create_response import BrowserCreateResponse
from ...types.browser_update_response import BrowserUpdateResponse
from ...types.browser_fingerprint_param import BrowserFingerprintParam
from ...types.browser_retrieve_response import BrowserRetrieveResponse
from ...types.browser_proxy_config_param import BrowserProxyConfigParam
from ...types.browser_captcha_solver_param import BrowserCaptchaSolverParam
from ...types.browser_network_config_param import BrowserNetworkConfigParam
from ...types.browser_network_update_param import BrowserNetworkUpdateParam
from ...types.shared_params.browser_profile import BrowserProfile
from ...types.browser_location_request_param import BrowserLocationRequestParam
from ...types.shared_params.browser_viewport import BrowserViewport
from ...types.shared_params.browser_extension import BrowserExtension
from ...types.browser_challenge_handling_param import BrowserChallengeHandlingParam
from ...types.browser_location_update_request_param import BrowserLocationUpdateRequestParam

__all__ = ["BrowsersResource", "AsyncBrowsersResource"]


class BrowsersResource(SyncAPIResource):
    @cached_property
    def telemetry(self) -> TelemetryResource:
        """
        Stream live telemetry events from a browser session, and manage the destinations sessions export them to.
        """
        return TelemetryResource(self._client)

    @cached_property
    def live_view(self) -> LiveViewResource:
        """Create and manage browser sessions."""
        return LiveViewResource(self._client)

    @cached_property
    def replays(self) -> ReplaysResource:
        """Record and manage browser session video replays."""
        return ReplaysResource(self._client)

    @cached_property
    def fs(self) -> FsResource:
        """Read, write, and manage files on the browser instance."""
        return FsResource(self._client)

    @cached_property
    def process(self) -> ProcessResource:
        """Execute and manage processes on the browser instance."""
        return ProcessResource(self._client)

    @cached_property
    def logs(self) -> LogsResource:
        """Stream logs from the browser instance."""
        return LogsResource(self._client)

    @cached_property
    def computer(self) -> ComputerResource:
        """Control mouse, keyboard, and screen on the browser instance."""
        return ComputerResource(self._client)

    @cached_property
    def playwright(self) -> PlaywrightResource:
        """
        Execute Playwright code against the browser instance and manage the executors it runs in.
        """
        return PlaywrightResource(self._client)

    @cached_property
    def webmcp(self) -> WebmcpResource:
        """Discover and invoke native page tools across the browser instance."""
        return WebmcpResource(self._client)

    @cached_property
    def with_raw_response(self) -> BrowsersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#accessing-raw-response-data-eg-headers
        """
        return BrowsersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BrowsersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#with_streaming_response
        """
        return BrowsersResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        bandwidth: BrowserBandwidthParam | Omit = omit,
        captcha_solver: BrowserCaptchaSolverParam | Omit = omit,
        challenge_handling: BrowserChallengeHandlingParam | Omit = omit,
        chrome_policy: Dict[str, object] | Omit = omit,
        extensions: Iterable[BrowserExtension] | Omit = omit,
        fingerprint: BrowserFingerprintParam | Omit = omit,
        gpu: bool | Omit = omit,
        headless: bool | Omit = omit,
        invocation_id: str | Omit = omit,
        kiosk_mode: bool | Omit = omit,
        location: BrowserLocationRequestParam | Omit = omit,
        memory: BrowserMemoryRequest | Omit = omit,
        name: str | Omit = omit,
        network: BrowserNetworkConfigParam | Omit = omit,
        platform: BrowserPlatformParam | Omit = omit,
        profile: BrowserProfile | Omit = omit,
        proxy: BrowserProxyConfigParam | Omit = omit,
        proxy_id: str | Omit = omit,
        region: Literal["us-east", "us-west", "eu-west", "ap-southeast"] | Omit = omit,
        standby_idle_timeout_seconds: int | Omit = omit,
        start_replay: bool | Omit = omit,
        start_url: str | Omit = omit,
        stealth: bool | Omit = omit,
        tags: TagsParam | Omit = omit,
        telemetry: Optional[browser_create_params.Telemetry] | Omit = omit,
        timeout_seconds: int | Omit = omit,
        vaults: Iterable[VaultReferenceParam] | Omit = omit,
        video_memory: BrowserVideoMemory | Omit = omit,
        viewport: BrowserViewport | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BrowserCreateResponse:
        """Create a new browser session from within an action.

        Returns 409 with code
        `profile_storage_unavailable` if the requested profile is stored in the
        organization's own storage bucket and that storage is paused or Kernel can't
        reach it, or the object there doesn't start with a profile archive's header or
        is larger than 4 GiB.

        Args:
          bandwidth: Lower the browser's network bandwidth limits. Omit to use the default limits.
              Can be changed later with PATCH /browsers/{id_or_name}. Not supported on macOS
              browsers. The limits are not returned in browser responses.

          captcha_solver: Deprecated alias of challenge_handling. Cannot be combined with a different
              challenge_handling value.

          challenge_handling: Automatic challenge handling, including CAPTCHA solving. Disabled by default.
              Enabling it does not select a proxy: when proxy is omitted, the browser uses
              direct egress unless stealth=true.

          chrome_policy: Custom Chrome enterprise policy overrides applied to this browser session. Keys
              are Chrome enterprise policy names; values must match their expected types.
              Blocked: kernel-managed policies (extensions, proxy, CDP/automation). See
              https://chromeenterprise.google/policies/

          extensions: List of browser extensions to load into the session. Provide each by id or name.

          fingerprint: Closed beta: contact Kernel to enable fingerprint overrides for your
              organization. Overrides browser attributes presented to websites for this
              session. Supports linux and macos and requires challenge_handling.enabled=true,
              headless=false, gpu=false, and default memory. Omit to preserve the default
              browser behavior.

          gpu: If true, enables GPU acceleration for the browser session. Requires Start-Up or
              Enterprise plan, headless=false, and region=us-east.

          headless: If true, launches the browser using a headless image (no VNC/GUI). Defaults to
              false.

          invocation_id: action invocation ID

          kiosk_mode: If true, launches the browser in kiosk mode to hide address bar and tabs in live
              view.

          location: Optional timezone and locale overrides. Each omitted field uses the managed
              proxy's configured geography when available for the session, otherwise the
              browser region default.

          memory:
              Memory for a non-GPU browser. Headless: 1GiB (default), 2GiB, or 4GiB. Headful:
              8GiB (default) or 16GiB.

          name: Optional human-readable name for the browser session, used to find it later in
              the dashboard. Must be unique among active sessions within the project. Can be
              changed later via PATCH /browsers/{id_or_name}.

          network: Network configuration for the browser session. Only allowed_hosts can be changed
              after creation, with PATCH /browsers/{id_or_name}.

          platform: Host platform for the browser. Omit it, or set `os` to `linux`, for a Linux
              browser. This is the operating system the browser runs on; `fingerprint.os` only
              changes what a Linux browser reports to websites. macOS browsers require an
              active Start-Up or Enterprise plan (including Start-Up trials); other plans get
              403 `insufficient_plan`. macOS browsers are headful and run only in `us-east`.
              Requests can return 503 `platform_unavailable` when no macOS capacity is
              configured. A macOS request that sets `headless: true`, `memory`, `gpu`,
              `video_memory`, `fingerprint`, `bandwidth`, `standby_idle_timeout_seconds`, or a
              region other than `us-east` returns 400 `unsupported_configuration`, listing
              those fields in `unsupported_fields`. Browser locale and timezone overrides do
              not change placement.

          profile: Profile selection for the browser session. Provide either id or name. If
              specified, the matching profile will be loaded into the browser session.
              Profiles must be created beforehand.

          proxy: Proxy configuration for the browser session. Provide exactly one of mode, id, or
              name. Cannot be combined with proxy_id. Omit to use direct egress, or Kernel's
              default stealth proxy when stealth=true. Set mode to direct to force direct
              egress. Set mode to auto to use Kernel's default stealth proxy when
              challenge_handling.enabled=true, or direct egress otherwise. Select id or name
              to use that proxy. Proxy selection does not change challenge handling behavior.

          proxy_id: Optional proxy to associate to the browser session. Must reference a proxy in
              the same project as the browser session. Deprecated in favor of proxy.

          region: Geographic region for the browser session. It is fixed once the session is
              created. Region selection requires a Start-Up or Enterprise plan, defaults to
              us-east when omitted on create.

          standby_idle_timeout_seconds: Seconds the browser waits after its last connection (CDP, WebDriver, or live
              view) closes before entering standby. A shorter value reduces billed idle time
              for bursty workloads; a longer value keeps the browser awake between closely
              spaced connections. Defaults to the platform default when omitted. Minimum
              allowed is 10 seconds. Maximum allowed is 300 seconds. Not supported with
              gpu=true or on macOS. Can be changed later via PATCH /browsers/{id_or_name}.

          start_replay: Start replay recording as part of creating this browser session.

          start_url: Optional URL to open when the browser session is created. Navigation is
              best-effort and is attempted after any location settings are applied.

          stealth: If true, enables challenge handling and, when proxy is omitted, uses Kernel's
              default stealth proxy. Defaults to false. Equivalent to
              challenge_handling.enabled=true with proxy.mode=auto. Cannot be combined with
              challenge_handling.enabled=false. Deprecated in favor of challenge_handling and
              proxy.

          tags: Optional user-defined key-value tags for the browser session, used to find and
              group sessions later. Can be changed later via PATCH /browsers/{id_or_name}. Up
              to 50 pairs.

          telemetry: Telemetry configuration for the browser session. Set enabled to true to start
              capture using VM defaults, or provide browser category settings. If omitted,
              null, set to an empty object ({}), set to enabled: false without browser
              category settings, or all four categories are explicitly disabled, capture is
              not started.

          timeout_seconds: The number of seconds of inactivity before the browser session is terminated.
              Activity includes CDP connections and live view connections. Defaults to 60
              seconds. Minimum allowed is 10 seconds. Maximum allowed is 259200 (72 hours). We
              check for inactivity every 5 seconds, so the actual timeout behavior you will
              see is +/- 5 seconds around the specified value.

          vaults: Project-scoped vaults to link to the browser session. Links are immutable after
              creation.

          video_memory: Video memory (VRAM) for a GPU browser session. Requires gpu=true. Defaults to
              3GiB, which comes with 4 vCPU and 6GiB memory. 6GiB comes with 8 vCPU and 12GiB
              memory. 2GiB and 4GiB are deprecated aliases for 3GiB and 6GiB.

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
            "/browsers",
            body=maybe_transform(
                {
                    "bandwidth": bandwidth,
                    "captcha_solver": captcha_solver,
                    "challenge_handling": challenge_handling,
                    "chrome_policy": chrome_policy,
                    "extensions": extensions,
                    "fingerprint": fingerprint,
                    "gpu": gpu,
                    "headless": headless,
                    "invocation_id": invocation_id,
                    "kiosk_mode": kiosk_mode,
                    "location": location,
                    "memory": memory,
                    "name": name,
                    "network": network,
                    "platform": platform,
                    "profile": profile,
                    "proxy": proxy,
                    "proxy_id": proxy_id,
                    "region": region,
                    "standby_idle_timeout_seconds": standby_idle_timeout_seconds,
                    "start_replay": start_replay,
                    "start_url": start_url,
                    "stealth": stealth,
                    "tags": tags,
                    "telemetry": telemetry,
                    "timeout_seconds": timeout_seconds,
                    "vaults": vaults,
                    "video_memory": video_memory,
                    "viewport": viewport,
                },
                browser_create_params.BrowserCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserCreateResponse,
        )

    def retrieve(
        self,
        id_or_name: str,
        *,
        include_cost: bool | Omit = omit,
        include_deleted: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BrowserRetrieveResponse:
        """
        Get information about a browser session.

        Args:
          include_cost: When true, includes the session's provisional usage cost in the response.

          include_deleted: When true, includes soft-deleted browser sessions in the lookup.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return self._get(
            path_template("/browsers/{id_or_name}", id_or_name=id_or_name),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "include_cost": include_cost,
                        "include_deleted": include_deleted,
                    },
                    browser_retrieve_params.BrowserRetrieveParams,
                ),
            ),
            cast_to=BrowserRetrieveResponse,
        )

    def update(
        self,
        id_or_name: str,
        *,
        bandwidth: BrowserBandwidthParam | Omit = omit,
        captcha_solver_enabled: bool | Omit = omit,
        challenge_handling_enabled: bool | Omit = omit,
        disable_default_proxy: bool | Omit = omit,
        location: BrowserLocationUpdateRequestParam | Omit = omit,
        name: Optional[str] | Omit = omit,
        network: BrowserNetworkUpdateParam | Omit = omit,
        profile: BrowserProfile | Omit = omit,
        proxy: BrowserProxyConfigParam | Omit = omit,
        proxy_id: Optional[str] | Omit = omit,
        standby_idle_timeout_seconds: int | Omit = omit,
        start_url: str | Omit = omit,
        tags: Optional[TagsParam] | Omit = omit,
        telemetry: Optional[browser_update_params.Telemetry] | Omit = omit,
        viewport: browser_update_params.Viewport | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BrowserUpdateResponse:
        """Update a browser session.

        Loading a profile returns 409 with code
        `profile_storage_unavailable` if the profile is stored in the organization's own
        storage bucket and that storage is paused or Kernel can't reach it, or the
        object there doesn't start with a profile archive's header or is larger than 4
        GiB.

        A proxy change that affects location applies the new location before saving the
        proxy binding. Traffic switches asynchronously. If the API returns
        `browser_location_unconfirmed`, create a new browser. If applying a saved
        override fails without a proxy change, retry the location update.

        Args:
          bandwidth: Change the browser's network bandwidth limits. Omit to leave them unchanged. Not
              supported on macOS browsers or browsers from a browser pool. Returns 409 when
              the browser can't apply the change right now; retry later. The limits are not
              returned in browser responses.

          captcha_solver_enabled: Deprecated alias of challenge_handling_enabled. Cannot be combined with a
              different challenge_handling_enabled value.

          challenge_handling_enabled: Enable or disable the browser's challenge handling immediately, without
              restarting the browser or interrupting the current page. Omit to leave it
              unchanged. Only available for browsers created with challenge handling, and for
              macOS browsers.

          disable_default_proxy: If true, stealth browsers connect directly instead of using the default stealth
              proxy. Deprecated in favor of proxy.mode.

          location: Omit a field to keep its override, set a string to replace it, or set `null` to
              clear it and use the session's proxy-derived value if available, otherwise the
              browser region default.

          name: Human-readable name for the browser session. Omit to leave unchanged, set to an
              empty string to clear the name. When set, must be unique among active sessions
              within the project.

          network: Network configuration changes to apply to the running browser session.

          profile: Profile to load into the browser session. Only allowed if the session does not
              already have a profile loaded.

          proxy: Proxy configuration to apply. Provide exactly one of mode, id, or name. Omit to
              leave the current configuration unchanged. Cannot be combined with proxy_id or
              disable_default_proxy. Set mode to direct to switch to direct egress. Set mode
              to auto to use Kernel's default stealth proxy for a browser with challenge
              handling enabled, or direct egress otherwise. Updating proxy does not change
              challenge handling behavior.

          proxy_id: ID of the proxy to use. Omit to leave unchanged, set to empty string to remove
              proxy. Deprecated in favor of proxy.

          standby_idle_timeout_seconds: Seconds the browser waits after its last connection closes before entering
              standby. Omit to leave unchanged. Minimum allowed is 10 seconds. Maximum allowed
              is 300 seconds. Not supported on GPU browsers or macOS browsers. A browser
              acquired from a browser pool returns to the platform default when released.

          start_url: Optional URL to navigate the browser to after applying this update. When a
              profile is loaded in the same update, this overrides the profile's restored
              tabs. Navigation is best-effort, so failures do not fail the update. Omit or set
              to an empty string to leave the current page unchanged.

          tags: User-defined key-value tags for the browser session. Omit to leave unchanged.
              Provide a map to replace the entire tag set (full replace, not a merge). Set to
              an empty object ({}) to clear all tags. Up to 50 pairs.

          telemetry: Telemetry configuration. Omit, set to null, or set to an empty object ({}) to
              leave the existing configuration unchanged. Set enabled to true to enable
              capture using VM defaults. Set enabled to false to stop capture. Provide browser
              category settings for per-category updates. Explicitly disabling all four
              categories also stops capture.

          viewport: Viewport configuration to apply to the browser session.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return self._patch(
            path_template("/browsers/{id_or_name}", id_or_name=id_or_name),
            body=maybe_transform(
                {
                    "bandwidth": bandwidth,
                    "captcha_solver_enabled": captcha_solver_enabled,
                    "challenge_handling_enabled": challenge_handling_enabled,
                    "disable_default_proxy": disable_default_proxy,
                    "location": location,
                    "name": name,
                    "network": network,
                    "profile": profile,
                    "proxy": proxy,
                    "proxy_id": proxy_id,
                    "standby_idle_timeout_seconds": standby_idle_timeout_seconds,
                    "start_url": start_url,
                    "tags": tags,
                    "telemetry": telemetry,
                    "viewport": viewport,
                },
                browser_update_params.BrowserUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserUpdateResponse,
        )

    def list(
        self,
        *,
        include_deleted: bool | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        page_token: str | Omit = omit,
        query: str | Omit = omit,
        region: Literal["us-east", "us-west", "eu-west", "ap-southeast"] | Omit = omit,
        status: Literal["active", "deleted", "all"] | Omit = omit,
        tags: Dict[str, str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPageTokenPagination[BrowserListResponse]:
        """List all browser sessions with pagination support.

        Use status parameter to
        filter by session state.

        Args:
          include_deleted: Deprecated: Use status=all instead. When true, includes soft-deleted browser
              sessions in the results alongside active sessions.

          limit: Maximum number of results to return. Defaults to 20, maximum 100.

          offset: Deprecated: Use page_token instead. Number of results to skip. Defaults to 0.
              Ignored when page_token is set.

          page_token: Page token from X-Next-Page-Token for the next page of results.

          query: Search browsers by name, session ID, profile name or ID, proxy ID, or pool name.
              With `status=deleted` or `status=all`, only browsers created in the last 24
              hours are searched, including active ones; use `status=active` to search all
              active browsers.

          region: Filter sessions by geographic region. Omit to list sessions in all regions.

          status: Filter sessions by status. "active" returns only active sessions (default),
              "deleted" returns only soft-deleted sessions, "all" returns both.

          tags: Filter sessions by tag key-value pairs using deepObject style, e.g.
              ?tags[team]=backend&tags[env]=staging. Multiple pairs are ANDed: a session must
              match every supplied pair exactly. With `status=deleted` or `status=all`, only
              browsers created in the last 24 hours are matched; use `status=active` to match
              all active browsers.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/browsers",
            page=SyncPageTokenPagination[BrowserListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "include_deleted": include_deleted,
                        "limit": limit,
                        "offset": offset,
                        "page_token": page_token,
                        "query": query,
                        "region": region,
                        "status": status,
                        "tags": tags,
                    },
                    browser_list_params.BrowserListParams,
                ),
            ),
            model=BrowserListResponse,
        )

    def curl(
        self,
        id_or_name: str,
        *,
        url: str,
        body: str | Omit = omit,
        headers: Dict[str, str] | Omit = omit,
        method: Literal["GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"] | Omit = omit,
        response_encoding: Literal["utf8", "base64"] | Omit = omit,
        timeout_ms: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BrowserCurlResponse:
        """
        Sends an HTTP request through Chrome's HTTP request stack, inheriting the
        browser's TLS fingerprint, cookies, proxy configuration, and headers. Returns a
        structured JSON response with status, headers, body, and timing.

        Args:
          url: Target URL (must be http or https).

          body: Request body (for POST/PUT/PATCH).

          headers: Custom headers merged with browser defaults.

          method: HTTP method.

          response_encoding: Encoding for the response body. Use base64 for binary content.

          timeout_ms: Request timeout in milliseconds.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return self._post(
            path_template("/browsers/{id_or_name}/curl", id_or_name=id_or_name),
            body=maybe_transform(
                {
                    "url": url,
                    "body": body,
                    "headers": headers,
                    "method": method,
                    "response_encoding": response_encoding,
                    "timeout_ms": timeout_ms,
                },
                browser_curl_params.BrowserCurlParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserCurlResponse,
        )

    def request(
        self,
        id: str,
        method: str,
        url: str,
        *,
        content: bytes | bytearray | memoryview | str | Iterable[bytes] | None = None,
        json: Body | None = None,
        headers: Mapping[str, str] | None = None,
        params: Mapping[str, object] | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> httpx.Response:
        route = self._client.browser_route_cache.get(id)
        if route is None:
            raise ValueError(
                f"browser route cache does not contain session {id}; create, retrieve, or list the browser before calling browsers.request"
            )
        return request_via_browser_route(
            self._client,
            route,
            method,
            url,
            content=content,
            json=json,
            headers=headers,
            params=params,
            timeout=timeout,
        )

    @contextmanager
    def stream(
        self,
        id: str,
        method: str,
        url: str,
        *,
        content: bytes | bytearray | memoryview | str | Iterable[bytes] | None = None,
        headers: Mapping[str, str] | None = None,
        params: Mapping[str, object] | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Iterator[httpx.Response]:
        route = self._client.browser_route_cache.get(id)
        if route is None:
            raise ValueError(
                f"browser route cache does not contain session {id}; create, retrieve, or list the browser before calling browsers.stream"
            )
        with stream_via_browser_route(
            self._client,
            route,
            method,
            url,
            content=content,
            headers=headers,
            params=params,
            timeout=timeout,
        ) as resp:
            yield resp

    def delete_by_id(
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
        Delete a browser session by ID or name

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
        return self._delete(
            path_template("/browsers/{id_or_name}", id_or_name=id_or_name),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def load_extensions(
        self,
        id_or_name: str,
        *,
        extensions: Iterable[browser_load_extensions_params.Extension],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Loads one or more unpacked extensions using live CDP activation when eligible.
        Chromium restarts when enterprise policy requires it or live activation fails.

        Args:
          extensions: List of extensions to upload and activate

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        body = deepcopy_with_paths({"extensions": extensions}, [["extensions", "<array>", "zip_file"]])
        files = extract_files(cast(Mapping[str, object], body), paths=[["extensions", "<array>", "zip_file"]])
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers["Content-Type"] = "multipart/form-data"
        return self._post(
            path_template("/browsers/{id_or_name}/extensions", id_or_name=id_or_name),
            body=maybe_transform(body, browser_load_extensions_params.BrowserLoadExtensionsParams),
            files=files,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def repl(
        self,
        id_or_name: str,
        *,
        code: str,
        reset: bool | Omit = omit,
        timeout_sec: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BrowserReplResult:
        """
        Execute JavaScript in a persistent Node.js runtime inside the browser VM.
        Top-level bindings, closures, mutations, and dynamically imported modules
        persist across calls until the REPL is reset or replaced. Start with
        `repl.help()` to list available methods, or call `repl.help("click")` for
        detailed help.

        Expression values are ignored. Emit ordered text or image output with
        `repl.write(...)`, console methods, or `repl.emitImage(...)`. The runtime also
        exposes browser-control helpers, WebMCP, Patchright, Playwright, and raw CDP.

        Executions are serialized. A timeout, crash, OOM, or protocol failure terminates
        the REPL and changes its `repl_id`. This is unrestricted code execution inside
        the browser VM and is not sandboxed.

        Args:
          code: JavaScript evaluated in a persistent Node.js runtime. Top-level bindings persist
              until the browser VM's API process exits, the REPL is reset, or the REPL is
              terminated after a crash or timeout. Static top-level imports are unsupported;
              use dynamic `import()`. Expression values are ignored; emit output with
              `repl.write(...)`, console methods, or `repl.emitImage(...)`. May be empty only
              when `reset` is true.

          reset: Terminate the current REPL, start a fresh one, and then evaluate code.

          timeout_sec: Maximum execution time in seconds. Default is 60.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return self._post(
            path_template("/browsers/{id_or_name}/repl", id_or_name=id_or_name),
            body=maybe_transform(
                {
                    "code": code,
                    "reset": reset,
                    "timeout_sec": timeout_sec,
                },
                browser_repl_params.BrowserReplParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserReplResult,
        )

    def save_profile(
        self,
        id_or_name: str,
        *,
        id: str | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Profile:
        """
        Saves the running browser's current user-data state to an existing or new
        profile without ending the browser session.

        Saving restarts the browser. Active CDP and WebDriver connections are closed and
        must reconnect, and WebDriver clients must create a new session. Open tabs are
        restored, but pages reload and in-memory page state is lost. The browser is
        stopped only while its user data is copied; this request returns once the
        restarted browser accepts CDP connections again and the profile has been
        uploaded. Caches, Service Worker storage and Google Drive IndexedDB data are
        left out of the saved profile but kept in the running browser.

        This does not attach the destination profile to the browser or change its
        save_changes setting. Active browsers that already loaded the destination
        profile keep their in-memory state. Pools with refresh_on_profile_update enabled
        flush idle sessions and replenish them from the new snapshot; other browsers
        receive it the next time they load the profile. When saves made with this
        endpoint to the same profile overlap, the save that started most recently wins,
        even if an earlier one finishes later. The automatic save at the end of a
        session whose profile has save_changes enabled is ordered against these saves by
        when each finishes.

        A successful save restarts the browser's inactivity timeout (timeout_seconds). A
        failed save leaves it unchanged.

        Returns 409 when the browser is no longer active, when a pooled browser was
        released or reacquired after the request was made (browser_lease_changed), or
        when the browser is briefly unable to accept a save (browser_busy), in which
        case the request can be retried.

        Profiles stored in the organization's own storage bucket can't be saved from a
        running browser: this returns 400 with code `unsupported_profile_storage`. Their
        changes are saved at the end of a session that loaded them with save_changes
        enabled. Saving to a new profile that would be stored there returns the same
        400, or 409 with code `profile_storage_unavailable` if that storage is paused.

        Args:
          id: Existing profile ID to overwrite.

          name: Profile name to overwrite or create.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return self._post(
            path_template("/browsers/{id_or_name}/profiles", id_or_name=id_or_name),
            body=maybe_transform(
                {
                    "id": id,
                    "name": name,
                },
                browser_save_profile_params.BrowserSaveProfileParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Profile,
        )


class AsyncBrowsersResource(AsyncAPIResource):
    @cached_property
    def telemetry(self) -> AsyncTelemetryResource:
        """
        Stream live telemetry events from a browser session, and manage the destinations sessions export them to.
        """
        return AsyncTelemetryResource(self._client)

    @cached_property
    def live_view(self) -> AsyncLiveViewResource:
        """Create and manage browser sessions."""
        return AsyncLiveViewResource(self._client)

    @cached_property
    def replays(self) -> AsyncReplaysResource:
        """Record and manage browser session video replays."""
        return AsyncReplaysResource(self._client)

    @cached_property
    def fs(self) -> AsyncFsResource:
        """Read, write, and manage files on the browser instance."""
        return AsyncFsResource(self._client)

    @cached_property
    def process(self) -> AsyncProcessResource:
        """Execute and manage processes on the browser instance."""
        return AsyncProcessResource(self._client)

    @cached_property
    def logs(self) -> AsyncLogsResource:
        """Stream logs from the browser instance."""
        return AsyncLogsResource(self._client)

    @cached_property
    def computer(self) -> AsyncComputerResource:
        """Control mouse, keyboard, and screen on the browser instance."""
        return AsyncComputerResource(self._client)

    @cached_property
    def playwright(self) -> AsyncPlaywrightResource:
        """
        Execute Playwright code against the browser instance and manage the executors it runs in.
        """
        return AsyncPlaywrightResource(self._client)

    @cached_property
    def webmcp(self) -> AsyncWebmcpResource:
        """Discover and invoke native page tools across the browser instance."""
        return AsyncWebmcpResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncBrowsersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncBrowsersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncBrowsersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/kernel/kernel-python-sdk#with_streaming_response
        """
        return AsyncBrowsersResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        bandwidth: BrowserBandwidthParam | Omit = omit,
        captcha_solver: BrowserCaptchaSolverParam | Omit = omit,
        challenge_handling: BrowserChallengeHandlingParam | Omit = omit,
        chrome_policy: Dict[str, object] | Omit = omit,
        extensions: Iterable[BrowserExtension] | Omit = omit,
        fingerprint: BrowserFingerprintParam | Omit = omit,
        gpu: bool | Omit = omit,
        headless: bool | Omit = omit,
        invocation_id: str | Omit = omit,
        kiosk_mode: bool | Omit = omit,
        location: BrowserLocationRequestParam | Omit = omit,
        memory: BrowserMemoryRequest | Omit = omit,
        name: str | Omit = omit,
        network: BrowserNetworkConfigParam | Omit = omit,
        platform: BrowserPlatformParam | Omit = omit,
        profile: BrowserProfile | Omit = omit,
        proxy: BrowserProxyConfigParam | Omit = omit,
        proxy_id: str | Omit = omit,
        region: Literal["us-east", "us-west", "eu-west", "ap-southeast"] | Omit = omit,
        standby_idle_timeout_seconds: int | Omit = omit,
        start_replay: bool | Omit = omit,
        start_url: str | Omit = omit,
        stealth: bool | Omit = omit,
        tags: TagsParam | Omit = omit,
        telemetry: Optional[browser_create_params.Telemetry] | Omit = omit,
        timeout_seconds: int | Omit = omit,
        vaults: Iterable[VaultReferenceParam] | Omit = omit,
        video_memory: BrowserVideoMemory | Omit = omit,
        viewport: BrowserViewport | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BrowserCreateResponse:
        """Create a new browser session from within an action.

        Returns 409 with code
        `profile_storage_unavailable` if the requested profile is stored in the
        organization's own storage bucket and that storage is paused or Kernel can't
        reach it, or the object there doesn't start with a profile archive's header or
        is larger than 4 GiB.

        Args:
          bandwidth: Lower the browser's network bandwidth limits. Omit to use the default limits.
              Can be changed later with PATCH /browsers/{id_or_name}. Not supported on macOS
              browsers. The limits are not returned in browser responses.

          captcha_solver: Deprecated alias of challenge_handling. Cannot be combined with a different
              challenge_handling value.

          challenge_handling: Automatic challenge handling, including CAPTCHA solving. Disabled by default.
              Enabling it does not select a proxy: when proxy is omitted, the browser uses
              direct egress unless stealth=true.

          chrome_policy: Custom Chrome enterprise policy overrides applied to this browser session. Keys
              are Chrome enterprise policy names; values must match their expected types.
              Blocked: kernel-managed policies (extensions, proxy, CDP/automation). See
              https://chromeenterprise.google/policies/

          extensions: List of browser extensions to load into the session. Provide each by id or name.

          fingerprint: Closed beta: contact Kernel to enable fingerprint overrides for your
              organization. Overrides browser attributes presented to websites for this
              session. Supports linux and macos and requires challenge_handling.enabled=true,
              headless=false, gpu=false, and default memory. Omit to preserve the default
              browser behavior.

          gpu: If true, enables GPU acceleration for the browser session. Requires Start-Up or
              Enterprise plan, headless=false, and region=us-east.

          headless: If true, launches the browser using a headless image (no VNC/GUI). Defaults to
              false.

          invocation_id: action invocation ID

          kiosk_mode: If true, launches the browser in kiosk mode to hide address bar and tabs in live
              view.

          location: Optional timezone and locale overrides. Each omitted field uses the managed
              proxy's configured geography when available for the session, otherwise the
              browser region default.

          memory:
              Memory for a non-GPU browser. Headless: 1GiB (default), 2GiB, or 4GiB. Headful:
              8GiB (default) or 16GiB.

          name: Optional human-readable name for the browser session, used to find it later in
              the dashboard. Must be unique among active sessions within the project. Can be
              changed later via PATCH /browsers/{id_or_name}.

          network: Network configuration for the browser session. Only allowed_hosts can be changed
              after creation, with PATCH /browsers/{id_or_name}.

          platform: Host platform for the browser. Omit it, or set `os` to `linux`, for a Linux
              browser. This is the operating system the browser runs on; `fingerprint.os` only
              changes what a Linux browser reports to websites. macOS browsers require an
              active Start-Up or Enterprise plan (including Start-Up trials); other plans get
              403 `insufficient_plan`. macOS browsers are headful and run only in `us-east`.
              Requests can return 503 `platform_unavailable` when no macOS capacity is
              configured. A macOS request that sets `headless: true`, `memory`, `gpu`,
              `video_memory`, `fingerprint`, `bandwidth`, `standby_idle_timeout_seconds`, or a
              region other than `us-east` returns 400 `unsupported_configuration`, listing
              those fields in `unsupported_fields`. Browser locale and timezone overrides do
              not change placement.

          profile: Profile selection for the browser session. Provide either id or name. If
              specified, the matching profile will be loaded into the browser session.
              Profiles must be created beforehand.

          proxy: Proxy configuration for the browser session. Provide exactly one of mode, id, or
              name. Cannot be combined with proxy_id. Omit to use direct egress, or Kernel's
              default stealth proxy when stealth=true. Set mode to direct to force direct
              egress. Set mode to auto to use Kernel's default stealth proxy when
              challenge_handling.enabled=true, or direct egress otherwise. Select id or name
              to use that proxy. Proxy selection does not change challenge handling behavior.

          proxy_id: Optional proxy to associate to the browser session. Must reference a proxy in
              the same project as the browser session. Deprecated in favor of proxy.

          region: Geographic region for the browser session. It is fixed once the session is
              created. Region selection requires a Start-Up or Enterprise plan, defaults to
              us-east when omitted on create.

          standby_idle_timeout_seconds: Seconds the browser waits after its last connection (CDP, WebDriver, or live
              view) closes before entering standby. A shorter value reduces billed idle time
              for bursty workloads; a longer value keeps the browser awake between closely
              spaced connections. Defaults to the platform default when omitted. Minimum
              allowed is 10 seconds. Maximum allowed is 300 seconds. Not supported with
              gpu=true or on macOS. Can be changed later via PATCH /browsers/{id_or_name}.

          start_replay: Start replay recording as part of creating this browser session.

          start_url: Optional URL to open when the browser session is created. Navigation is
              best-effort and is attempted after any location settings are applied.

          stealth: If true, enables challenge handling and, when proxy is omitted, uses Kernel's
              default stealth proxy. Defaults to false. Equivalent to
              challenge_handling.enabled=true with proxy.mode=auto. Cannot be combined with
              challenge_handling.enabled=false. Deprecated in favor of challenge_handling and
              proxy.

          tags: Optional user-defined key-value tags for the browser session, used to find and
              group sessions later. Can be changed later via PATCH /browsers/{id_or_name}. Up
              to 50 pairs.

          telemetry: Telemetry configuration for the browser session. Set enabled to true to start
              capture using VM defaults, or provide browser category settings. If omitted,
              null, set to an empty object ({}), set to enabled: false without browser
              category settings, or all four categories are explicitly disabled, capture is
              not started.

          timeout_seconds: The number of seconds of inactivity before the browser session is terminated.
              Activity includes CDP connections and live view connections. Defaults to 60
              seconds. Minimum allowed is 10 seconds. Maximum allowed is 259200 (72 hours). We
              check for inactivity every 5 seconds, so the actual timeout behavior you will
              see is +/- 5 seconds around the specified value.

          vaults: Project-scoped vaults to link to the browser session. Links are immutable after
              creation.

          video_memory: Video memory (VRAM) for a GPU browser session. Requires gpu=true. Defaults to
              3GiB, which comes with 4 vCPU and 6GiB memory. 6GiB comes with 8 vCPU and 12GiB
              memory. 2GiB and 4GiB are deprecated aliases for 3GiB and 6GiB.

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
            "/browsers",
            body=await async_maybe_transform(
                {
                    "bandwidth": bandwidth,
                    "captcha_solver": captcha_solver,
                    "challenge_handling": challenge_handling,
                    "chrome_policy": chrome_policy,
                    "extensions": extensions,
                    "fingerprint": fingerprint,
                    "gpu": gpu,
                    "headless": headless,
                    "invocation_id": invocation_id,
                    "kiosk_mode": kiosk_mode,
                    "location": location,
                    "memory": memory,
                    "name": name,
                    "network": network,
                    "platform": platform,
                    "profile": profile,
                    "proxy": proxy,
                    "proxy_id": proxy_id,
                    "region": region,
                    "standby_idle_timeout_seconds": standby_idle_timeout_seconds,
                    "start_replay": start_replay,
                    "start_url": start_url,
                    "stealth": stealth,
                    "tags": tags,
                    "telemetry": telemetry,
                    "timeout_seconds": timeout_seconds,
                    "vaults": vaults,
                    "video_memory": video_memory,
                    "viewport": viewport,
                },
                browser_create_params.BrowserCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserCreateResponse,
        )

    async def retrieve(
        self,
        id_or_name: str,
        *,
        include_cost: bool | Omit = omit,
        include_deleted: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BrowserRetrieveResponse:
        """
        Get information about a browser session.

        Args:
          include_cost: When true, includes the session's provisional usage cost in the response.

          include_deleted: When true, includes soft-deleted browser sessions in the lookup.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return await self._get(
            path_template("/browsers/{id_or_name}", id_or_name=id_or_name),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "include_cost": include_cost,
                        "include_deleted": include_deleted,
                    },
                    browser_retrieve_params.BrowserRetrieveParams,
                ),
            ),
            cast_to=BrowserRetrieveResponse,
        )

    async def update(
        self,
        id_or_name: str,
        *,
        bandwidth: BrowserBandwidthParam | Omit = omit,
        captcha_solver_enabled: bool | Omit = omit,
        challenge_handling_enabled: bool | Omit = omit,
        disable_default_proxy: bool | Omit = omit,
        location: BrowserLocationUpdateRequestParam | Omit = omit,
        name: Optional[str] | Omit = omit,
        network: BrowserNetworkUpdateParam | Omit = omit,
        profile: BrowserProfile | Omit = omit,
        proxy: BrowserProxyConfigParam | Omit = omit,
        proxy_id: Optional[str] | Omit = omit,
        standby_idle_timeout_seconds: int | Omit = omit,
        start_url: str | Omit = omit,
        tags: Optional[TagsParam] | Omit = omit,
        telemetry: Optional[browser_update_params.Telemetry] | Omit = omit,
        viewport: browser_update_params.Viewport | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BrowserUpdateResponse:
        """Update a browser session.

        Loading a profile returns 409 with code
        `profile_storage_unavailable` if the profile is stored in the organization's own
        storage bucket and that storage is paused or Kernel can't reach it, or the
        object there doesn't start with a profile archive's header or is larger than 4
        GiB.

        A proxy change that affects location applies the new location before saving the
        proxy binding. Traffic switches asynchronously. If the API returns
        `browser_location_unconfirmed`, create a new browser. If applying a saved
        override fails without a proxy change, retry the location update.

        Args:
          bandwidth: Change the browser's network bandwidth limits. Omit to leave them unchanged. Not
              supported on macOS browsers or browsers from a browser pool. Returns 409 when
              the browser can't apply the change right now; retry later. The limits are not
              returned in browser responses.

          captcha_solver_enabled: Deprecated alias of challenge_handling_enabled. Cannot be combined with a
              different challenge_handling_enabled value.

          challenge_handling_enabled: Enable or disable the browser's challenge handling immediately, without
              restarting the browser or interrupting the current page. Omit to leave it
              unchanged. Only available for browsers created with challenge handling, and for
              macOS browsers.

          disable_default_proxy: If true, stealth browsers connect directly instead of using the default stealth
              proxy. Deprecated in favor of proxy.mode.

          location: Omit a field to keep its override, set a string to replace it, or set `null` to
              clear it and use the session's proxy-derived value if available, otherwise the
              browser region default.

          name: Human-readable name for the browser session. Omit to leave unchanged, set to an
              empty string to clear the name. When set, must be unique among active sessions
              within the project.

          network: Network configuration changes to apply to the running browser session.

          profile: Profile to load into the browser session. Only allowed if the session does not
              already have a profile loaded.

          proxy: Proxy configuration to apply. Provide exactly one of mode, id, or name. Omit to
              leave the current configuration unchanged. Cannot be combined with proxy_id or
              disable_default_proxy. Set mode to direct to switch to direct egress. Set mode
              to auto to use Kernel's default stealth proxy for a browser with challenge
              handling enabled, or direct egress otherwise. Updating proxy does not change
              challenge handling behavior.

          proxy_id: ID of the proxy to use. Omit to leave unchanged, set to empty string to remove
              proxy. Deprecated in favor of proxy.

          standby_idle_timeout_seconds: Seconds the browser waits after its last connection closes before entering
              standby. Omit to leave unchanged. Minimum allowed is 10 seconds. Maximum allowed
              is 300 seconds. Not supported on GPU browsers or macOS browsers. A browser
              acquired from a browser pool returns to the platform default when released.

          start_url: Optional URL to navigate the browser to after applying this update. When a
              profile is loaded in the same update, this overrides the profile's restored
              tabs. Navigation is best-effort, so failures do not fail the update. Omit or set
              to an empty string to leave the current page unchanged.

          tags: User-defined key-value tags for the browser session. Omit to leave unchanged.
              Provide a map to replace the entire tag set (full replace, not a merge). Set to
              an empty object ({}) to clear all tags. Up to 50 pairs.

          telemetry: Telemetry configuration. Omit, set to null, or set to an empty object ({}) to
              leave the existing configuration unchanged. Set enabled to true to enable
              capture using VM defaults. Set enabled to false to stop capture. Provide browser
              category settings for per-category updates. Explicitly disabling all four
              categories also stops capture.

          viewport: Viewport configuration to apply to the browser session.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return await self._patch(
            path_template("/browsers/{id_or_name}", id_or_name=id_or_name),
            body=await async_maybe_transform(
                {
                    "bandwidth": bandwidth,
                    "captcha_solver_enabled": captcha_solver_enabled,
                    "challenge_handling_enabled": challenge_handling_enabled,
                    "disable_default_proxy": disable_default_proxy,
                    "location": location,
                    "name": name,
                    "network": network,
                    "profile": profile,
                    "proxy": proxy,
                    "proxy_id": proxy_id,
                    "standby_idle_timeout_seconds": standby_idle_timeout_seconds,
                    "start_url": start_url,
                    "tags": tags,
                    "telemetry": telemetry,
                    "viewport": viewport,
                },
                browser_update_params.BrowserUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserUpdateResponse,
        )

    def list(
        self,
        *,
        include_deleted: bool | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        page_token: str | Omit = omit,
        query: str | Omit = omit,
        region: Literal["us-east", "us-west", "eu-west", "ap-southeast"] | Omit = omit,
        status: Literal["active", "deleted", "all"] | Omit = omit,
        tags: Dict[str, str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[BrowserListResponse, AsyncPageTokenPagination[BrowserListResponse]]:
        """List all browser sessions with pagination support.

        Use status parameter to
        filter by session state.

        Args:
          include_deleted: Deprecated: Use status=all instead. When true, includes soft-deleted browser
              sessions in the results alongside active sessions.

          limit: Maximum number of results to return. Defaults to 20, maximum 100.

          offset: Deprecated: Use page_token instead. Number of results to skip. Defaults to 0.
              Ignored when page_token is set.

          page_token: Page token from X-Next-Page-Token for the next page of results.

          query: Search browsers by name, session ID, profile name or ID, proxy ID, or pool name.
              With `status=deleted` or `status=all`, only browsers created in the last 24
              hours are searched, including active ones; use `status=active` to search all
              active browsers.

          region: Filter sessions by geographic region. Omit to list sessions in all regions.

          status: Filter sessions by status. "active" returns only active sessions (default),
              "deleted" returns only soft-deleted sessions, "all" returns both.

          tags: Filter sessions by tag key-value pairs using deepObject style, e.g.
              ?tags[team]=backend&tags[env]=staging. Multiple pairs are ANDed: a session must
              match every supplied pair exactly. With `status=deleted` or `status=all`, only
              browsers created in the last 24 hours are matched; use `status=active` to match
              all active browsers.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/browsers",
            page=AsyncPageTokenPagination[BrowserListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "include_deleted": include_deleted,
                        "limit": limit,
                        "offset": offset,
                        "page_token": page_token,
                        "query": query,
                        "region": region,
                        "status": status,
                        "tags": tags,
                    },
                    browser_list_params.BrowserListParams,
                ),
            ),
            model=BrowserListResponse,
        )

    async def curl(
        self,
        id_or_name: str,
        *,
        url: str,
        body: str | Omit = omit,
        headers: Dict[str, str] | Omit = omit,
        method: Literal["GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"] | Omit = omit,
        response_encoding: Literal["utf8", "base64"] | Omit = omit,
        timeout_ms: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BrowserCurlResponse:
        """
        Sends an HTTP request through Chrome's HTTP request stack, inheriting the
        browser's TLS fingerprint, cookies, proxy configuration, and headers. Returns a
        structured JSON response with status, headers, body, and timing.

        Args:
          url: Target URL (must be http or https).

          body: Request body (for POST/PUT/PATCH).

          headers: Custom headers merged with browser defaults.

          method: HTTP method.

          response_encoding: Encoding for the response body. Use base64 for binary content.

          timeout_ms: Request timeout in milliseconds.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return await self._post(
            path_template("/browsers/{id_or_name}/curl", id_or_name=id_or_name),
            body=await async_maybe_transform(
                {
                    "url": url,
                    "body": body,
                    "headers": headers,
                    "method": method,
                    "response_encoding": response_encoding,
                    "timeout_ms": timeout_ms,
                },
                browser_curl_params.BrowserCurlParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserCurlResponse,
        )

    async def request(
        self,
        id: str,
        method: str,
        url: str,
        *,
        content: bytes | bytearray | memoryview | str | Iterable[bytes] | None = None,
        json: Body | None = None,
        headers: Mapping[str, str] | None = None,
        params: Mapping[str, object] | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> httpx.Response:
        route = self._client.browser_route_cache.get(id)
        if route is None:
            raise ValueError(
                f"browser route cache does not contain session {id}; create, retrieve, or list the browser before calling browsers.request"
            )
        return await async_request_via_browser_route(
            self._client,
            route,
            method,
            url,
            content=content,
            json=json,
            headers=headers,
            params=params,
            timeout=timeout,
        )

    @asynccontextmanager
    async def stream(
        self,
        id: str,
        method: str,
        url: str,
        *,
        content: bytes | bytearray | memoryview | str | Iterable[bytes] | None = None,
        headers: Mapping[str, str] | None = None,
        params: Mapping[str, object] | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncIterator[httpx.Response]:
        route = self._client.browser_route_cache.get(id)
        if route is None:
            raise ValueError(
                f"browser route cache does not contain session {id}; create, retrieve, or list the browser before calling browsers.stream"
            )
        async with async_stream_via_browser_route(
            self._client,
            route,
            method,
            url,
            content=content,
            headers=headers,
            params=params,
            timeout=timeout,
        ) as resp:
            yield resp

    async def delete_by_id(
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
        Delete a browser session by ID or name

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
        return await self._delete(
            path_template("/browsers/{id_or_name}", id_or_name=id_or_name),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def load_extensions(
        self,
        id_or_name: str,
        *,
        extensions: Iterable[browser_load_extensions_params.Extension],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Loads one or more unpacked extensions using live CDP activation when eligible.
        Chromium restarts when enterprise policy requires it or live activation fails.

        Args:
          extensions: List of extensions to upload and activate

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        body = deepcopy_with_paths({"extensions": extensions}, [["extensions", "<array>", "zip_file"]])
        files = extract_files(cast(Mapping[str, object], body), paths=[["extensions", "<array>", "zip_file"]])
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers["Content-Type"] = "multipart/form-data"
        return await self._post(
            path_template("/browsers/{id_or_name}/extensions", id_or_name=id_or_name),
            body=await async_maybe_transform(body, browser_load_extensions_params.BrowserLoadExtensionsParams),
            files=files,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def repl(
        self,
        id_or_name: str,
        *,
        code: str,
        reset: bool | Omit = omit,
        timeout_sec: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BrowserReplResult:
        """
        Execute JavaScript in a persistent Node.js runtime inside the browser VM.
        Top-level bindings, closures, mutations, and dynamically imported modules
        persist across calls until the REPL is reset or replaced. Start with
        `repl.help()` to list available methods, or call `repl.help("click")` for
        detailed help.

        Expression values are ignored. Emit ordered text or image output with
        `repl.write(...)`, console methods, or `repl.emitImage(...)`. The runtime also
        exposes browser-control helpers, WebMCP, Patchright, Playwright, and raw CDP.

        Executions are serialized. A timeout, crash, OOM, or protocol failure terminates
        the REPL and changes its `repl_id`. This is unrestricted code execution inside
        the browser VM and is not sandboxed.

        Args:
          code: JavaScript evaluated in a persistent Node.js runtime. Top-level bindings persist
              until the browser VM's API process exits, the REPL is reset, or the REPL is
              terminated after a crash or timeout. Static top-level imports are unsupported;
              use dynamic `import()`. Expression values are ignored; emit output with
              `repl.write(...)`, console methods, or `repl.emitImage(...)`. May be empty only
              when `reset` is true.

          reset: Terminate the current REPL, start a fresh one, and then evaluate code.

          timeout_sec: Maximum execution time in seconds. Default is 60.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return await self._post(
            path_template("/browsers/{id_or_name}/repl", id_or_name=id_or_name),
            body=await async_maybe_transform(
                {
                    "code": code,
                    "reset": reset,
                    "timeout_sec": timeout_sec,
                },
                browser_repl_params.BrowserReplParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BrowserReplResult,
        )

    async def save_profile(
        self,
        id_or_name: str,
        *,
        id: str | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Profile:
        """
        Saves the running browser's current user-data state to an existing or new
        profile without ending the browser session.

        Saving restarts the browser. Active CDP and WebDriver connections are closed and
        must reconnect, and WebDriver clients must create a new session. Open tabs are
        restored, but pages reload and in-memory page state is lost. The browser is
        stopped only while its user data is copied; this request returns once the
        restarted browser accepts CDP connections again and the profile has been
        uploaded. Caches, Service Worker storage and Google Drive IndexedDB data are
        left out of the saved profile but kept in the running browser.

        This does not attach the destination profile to the browser or change its
        save_changes setting. Active browsers that already loaded the destination
        profile keep their in-memory state. Pools with refresh_on_profile_update enabled
        flush idle sessions and replenish them from the new snapshot; other browsers
        receive it the next time they load the profile. When saves made with this
        endpoint to the same profile overlap, the save that started most recently wins,
        even if an earlier one finishes later. The automatic save at the end of a
        session whose profile has save_changes enabled is ordered against these saves by
        when each finishes.

        A successful save restarts the browser's inactivity timeout (timeout_seconds). A
        failed save leaves it unchanged.

        Returns 409 when the browser is no longer active, when a pooled browser was
        released or reacquired after the request was made (browser_lease_changed), or
        when the browser is briefly unable to accept a save (browser_busy), in which
        case the request can be retried.

        Profiles stored in the organization's own storage bucket can't be saved from a
        running browser: this returns 400 with code `unsupported_profile_storage`. Their
        changes are saved at the end of a session that loaded them with save_changes
        enabled. Saving to a new profile that would be stored there returns the same
        400, or 409 with code `profile_storage_unavailable` if that storage is paused.

        Args:
          id: Existing profile ID to overwrite.

          name: Profile name to overwrite or create.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id_or_name:
            raise ValueError(f"Expected a non-empty value for `id_or_name` but received {id_or_name!r}")
        return await self._post(
            path_template("/browsers/{id_or_name}/profiles", id_or_name=id_or_name),
            body=await async_maybe_transform(
                {
                    "id": id,
                    "name": name,
                },
                browser_save_profile_params.BrowserSaveProfileParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Profile,
        )


class BrowsersResourceWithRawResponse:
    def __init__(self, browsers: BrowsersResource) -> None:
        self._browsers = browsers

        self.create = to_raw_response_wrapper(
            browsers.create,
        )
        self.retrieve = to_raw_response_wrapper(
            browsers.retrieve,
        )
        self.update = to_raw_response_wrapper(
            browsers.update,
        )
        self.list = to_raw_response_wrapper(
            browsers.list,
        )
        self.curl = to_raw_response_wrapper(
            browsers.curl,
        )
        self.delete_by_id = to_raw_response_wrapper(
            browsers.delete_by_id,
        )
        self.load_extensions = to_raw_response_wrapper(
            browsers.load_extensions,
        )
        self.repl = to_raw_response_wrapper(
            browsers.repl,
        )
        self.save_profile = to_raw_response_wrapper(
            browsers.save_profile,
        )

    @cached_property
    def telemetry(self) -> TelemetryResourceWithRawResponse:
        """
        Stream live telemetry events from a browser session, and manage the destinations sessions export them to.
        """
        return TelemetryResourceWithRawResponse(self._browsers.telemetry)

    @cached_property
    def live_view(self) -> LiveViewResourceWithRawResponse:
        """Create and manage browser sessions."""
        return LiveViewResourceWithRawResponse(self._browsers.live_view)

    @cached_property
    def replays(self) -> ReplaysResourceWithRawResponse:
        """Record and manage browser session video replays."""
        return ReplaysResourceWithRawResponse(self._browsers.replays)

    @cached_property
    def fs(self) -> FsResourceWithRawResponse:
        """Read, write, and manage files on the browser instance."""
        return FsResourceWithRawResponse(self._browsers.fs)

    @cached_property
    def process(self) -> ProcessResourceWithRawResponse:
        """Execute and manage processes on the browser instance."""
        return ProcessResourceWithRawResponse(self._browsers.process)

    @cached_property
    def logs(self) -> LogsResourceWithRawResponse:
        """Stream logs from the browser instance."""
        return LogsResourceWithRawResponse(self._browsers.logs)

    @cached_property
    def computer(self) -> ComputerResourceWithRawResponse:
        """Control mouse, keyboard, and screen on the browser instance."""
        return ComputerResourceWithRawResponse(self._browsers.computer)

    @cached_property
    def playwright(self) -> PlaywrightResourceWithRawResponse:
        """
        Execute Playwright code against the browser instance and manage the executors it runs in.
        """
        return PlaywrightResourceWithRawResponse(self._browsers.playwright)

    @cached_property
    def webmcp(self) -> WebmcpResourceWithRawResponse:
        """Discover and invoke native page tools across the browser instance."""
        return WebmcpResourceWithRawResponse(self._browsers.webmcp)


class AsyncBrowsersResourceWithRawResponse:
    def __init__(self, browsers: AsyncBrowsersResource) -> None:
        self._browsers = browsers

        self.create = async_to_raw_response_wrapper(
            browsers.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            browsers.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            browsers.update,
        )
        self.list = async_to_raw_response_wrapper(
            browsers.list,
        )
        self.curl = async_to_raw_response_wrapper(
            browsers.curl,
        )
        self.delete_by_id = async_to_raw_response_wrapper(
            browsers.delete_by_id,
        )
        self.load_extensions = async_to_raw_response_wrapper(
            browsers.load_extensions,
        )
        self.repl = async_to_raw_response_wrapper(
            browsers.repl,
        )
        self.save_profile = async_to_raw_response_wrapper(
            browsers.save_profile,
        )

    @cached_property
    def telemetry(self) -> AsyncTelemetryResourceWithRawResponse:
        """
        Stream live telemetry events from a browser session, and manage the destinations sessions export them to.
        """
        return AsyncTelemetryResourceWithRawResponse(self._browsers.telemetry)

    @cached_property
    def live_view(self) -> AsyncLiveViewResourceWithRawResponse:
        """Create and manage browser sessions."""
        return AsyncLiveViewResourceWithRawResponse(self._browsers.live_view)

    @cached_property
    def replays(self) -> AsyncReplaysResourceWithRawResponse:
        """Record and manage browser session video replays."""
        return AsyncReplaysResourceWithRawResponse(self._browsers.replays)

    @cached_property
    def fs(self) -> AsyncFsResourceWithRawResponse:
        """Read, write, and manage files on the browser instance."""
        return AsyncFsResourceWithRawResponse(self._browsers.fs)

    @cached_property
    def process(self) -> AsyncProcessResourceWithRawResponse:
        """Execute and manage processes on the browser instance."""
        return AsyncProcessResourceWithRawResponse(self._browsers.process)

    @cached_property
    def logs(self) -> AsyncLogsResourceWithRawResponse:
        """Stream logs from the browser instance."""
        return AsyncLogsResourceWithRawResponse(self._browsers.logs)

    @cached_property
    def computer(self) -> AsyncComputerResourceWithRawResponse:
        """Control mouse, keyboard, and screen on the browser instance."""
        return AsyncComputerResourceWithRawResponse(self._browsers.computer)

    @cached_property
    def playwright(self) -> AsyncPlaywrightResourceWithRawResponse:
        """
        Execute Playwright code against the browser instance and manage the executors it runs in.
        """
        return AsyncPlaywrightResourceWithRawResponse(self._browsers.playwright)

    @cached_property
    def webmcp(self) -> AsyncWebmcpResourceWithRawResponse:
        """Discover and invoke native page tools across the browser instance."""
        return AsyncWebmcpResourceWithRawResponse(self._browsers.webmcp)


class BrowsersResourceWithStreamingResponse:
    def __init__(self, browsers: BrowsersResource) -> None:
        self._browsers = browsers

        self.create = to_streamed_response_wrapper(
            browsers.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            browsers.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            browsers.update,
        )
        self.list = to_streamed_response_wrapper(
            browsers.list,
        )
        self.curl = to_streamed_response_wrapper(
            browsers.curl,
        )
        self.delete_by_id = to_streamed_response_wrapper(
            browsers.delete_by_id,
        )
        self.load_extensions = to_streamed_response_wrapper(
            browsers.load_extensions,
        )
        self.repl = to_streamed_response_wrapper(
            browsers.repl,
        )
        self.save_profile = to_streamed_response_wrapper(
            browsers.save_profile,
        )

    @cached_property
    def telemetry(self) -> TelemetryResourceWithStreamingResponse:
        """
        Stream live telemetry events from a browser session, and manage the destinations sessions export them to.
        """
        return TelemetryResourceWithStreamingResponse(self._browsers.telemetry)

    @cached_property
    def live_view(self) -> LiveViewResourceWithStreamingResponse:
        """Create and manage browser sessions."""
        return LiveViewResourceWithStreamingResponse(self._browsers.live_view)

    @cached_property
    def replays(self) -> ReplaysResourceWithStreamingResponse:
        """Record and manage browser session video replays."""
        return ReplaysResourceWithStreamingResponse(self._browsers.replays)

    @cached_property
    def fs(self) -> FsResourceWithStreamingResponse:
        """Read, write, and manage files on the browser instance."""
        return FsResourceWithStreamingResponse(self._browsers.fs)

    @cached_property
    def process(self) -> ProcessResourceWithStreamingResponse:
        """Execute and manage processes on the browser instance."""
        return ProcessResourceWithStreamingResponse(self._browsers.process)

    @cached_property
    def logs(self) -> LogsResourceWithStreamingResponse:
        """Stream logs from the browser instance."""
        return LogsResourceWithStreamingResponse(self._browsers.logs)

    @cached_property
    def computer(self) -> ComputerResourceWithStreamingResponse:
        """Control mouse, keyboard, and screen on the browser instance."""
        return ComputerResourceWithStreamingResponse(self._browsers.computer)

    @cached_property
    def playwright(self) -> PlaywrightResourceWithStreamingResponse:
        """
        Execute Playwright code against the browser instance and manage the executors it runs in.
        """
        return PlaywrightResourceWithStreamingResponse(self._browsers.playwright)

    @cached_property
    def webmcp(self) -> WebmcpResourceWithStreamingResponse:
        """Discover and invoke native page tools across the browser instance."""
        return WebmcpResourceWithStreamingResponse(self._browsers.webmcp)


class AsyncBrowsersResourceWithStreamingResponse:
    def __init__(self, browsers: AsyncBrowsersResource) -> None:
        self._browsers = browsers

        self.create = async_to_streamed_response_wrapper(
            browsers.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            browsers.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            browsers.update,
        )
        self.list = async_to_streamed_response_wrapper(
            browsers.list,
        )
        self.curl = async_to_streamed_response_wrapper(
            browsers.curl,
        )
        self.delete_by_id = async_to_streamed_response_wrapper(
            browsers.delete_by_id,
        )
        self.load_extensions = async_to_streamed_response_wrapper(
            browsers.load_extensions,
        )
        self.repl = async_to_streamed_response_wrapper(
            browsers.repl,
        )
        self.save_profile = async_to_streamed_response_wrapper(
            browsers.save_profile,
        )

    @cached_property
    def telemetry(self) -> AsyncTelemetryResourceWithStreamingResponse:
        """
        Stream live telemetry events from a browser session, and manage the destinations sessions export them to.
        """
        return AsyncTelemetryResourceWithStreamingResponse(self._browsers.telemetry)

    @cached_property
    def live_view(self) -> AsyncLiveViewResourceWithStreamingResponse:
        """Create and manage browser sessions."""
        return AsyncLiveViewResourceWithStreamingResponse(self._browsers.live_view)

    @cached_property
    def replays(self) -> AsyncReplaysResourceWithStreamingResponse:
        """Record and manage browser session video replays."""
        return AsyncReplaysResourceWithStreamingResponse(self._browsers.replays)

    @cached_property
    def fs(self) -> AsyncFsResourceWithStreamingResponse:
        """Read, write, and manage files on the browser instance."""
        return AsyncFsResourceWithStreamingResponse(self._browsers.fs)

    @cached_property
    def process(self) -> AsyncProcessResourceWithStreamingResponse:
        """Execute and manage processes on the browser instance."""
        return AsyncProcessResourceWithStreamingResponse(self._browsers.process)

    @cached_property
    def logs(self) -> AsyncLogsResourceWithStreamingResponse:
        """Stream logs from the browser instance."""
        return AsyncLogsResourceWithStreamingResponse(self._browsers.logs)

    @cached_property
    def computer(self) -> AsyncComputerResourceWithStreamingResponse:
        """Control mouse, keyboard, and screen on the browser instance."""
        return AsyncComputerResourceWithStreamingResponse(self._browsers.computer)

    @cached_property
    def playwright(self) -> AsyncPlaywrightResourceWithStreamingResponse:
        """
        Execute Playwright code against the browser instance and manage the executors it runs in.
        """
        return AsyncPlaywrightResourceWithStreamingResponse(self._browsers.playwright)

    @cached_property
    def webmcp(self) -> AsyncWebmcpResourceWithStreamingResponse:
        """Discover and invoke native page tools across the browser instance."""
        return AsyncWebmcpResourceWithStreamingResponse(self._browsers.webmcp)
