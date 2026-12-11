# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable, Optional
from typing_extensions import Literal, TypedDict

from .browser_proxy_config_param import BrowserProxyConfigParam
from .browser_captcha_solver_param import BrowserCaptchaSolverParam
from .browser_network_config_param import BrowserNetworkConfigParam
from .shared_params.browser_viewport import BrowserViewport
from .shared_params.browser_extension import BrowserExtension
from .browser_challenge_handling_param import BrowserChallengeHandlingParam
from .browsers.browser_telemetry_categories_config_param import BrowserTelemetryCategoriesConfigParam

__all__ = [
    "BrowserPoolUpdateParams",
    "Profile",
    "Telemetry",
    "TelemetryExport",
    "TelemetryExportOtlp",
    "TelemetryExportOtlpDestination",
    "TelemetryStorage",
]


class BrowserPoolUpdateParams(TypedDict, total=False):
    captcha_solver: BrowserCaptchaSolverParam
    """Deprecated alias of challenge_handling.

    Cannot be combined with a different challenge_handling value.
    """

    challenge_handling: BrowserChallengeHandlingParam
    """
    If provided, replaces whether browsers in this pool automatically handle
    challenges such as CAPTCHAs. Enabling it on a pool with direct egress keeps
    direct egress unless proxy, proxy_id, or stealth=true is also set.
    """

    chrome_policy: Dict[str, object]
    """
    If provided, replaces the custom Chrome enterprise policy overrides applied to
    all browsers in this pool. Empty object clears any previously-set policy. Keys
    are Chrome enterprise policy names; values must match their expected types.
    Blocked: kernel-managed policies (extensions, proxy, CDP/automation). See
    https://chromeenterprise.google/policies/ The serialized JSON payload is capped
    at 5 MiB.
    """

    discard_all_idle: bool
    """
    Whether to discard all idle browsers and rebuild them immediately with the new
    configuration. Defaults to false. Only browsers that are idle when the update
    runs are rebuilt. A browser that is in use during the update keeps its original
    configuration, except that its allowlist is reset to the current pool baseline
    on release or the browser is replaced. For other configuration fields, if it is
    later released with `reuse: true` it returns to the pool with that stale
    configuration until it is discarded (by this flag on a later update, or by
    flushing the pool).
    """

    expected_network: BrowserNetworkConfigParam
    """Optional optimistic concurrency precondition.

    Send the network configuration from the last pool response, or {} when it has no
    network configuration. The entire update is rejected with 409 stale_network if
    the saved network differs, checked atomically with the write. Omit for
    unconditional updates. Explicit empty lists differ from omitted lists; route
    targets must match the saved references (resolved IDs, not equivalent proxy
    names).
    """

    extensions: Iterable[BrowserExtension]
    """If provided, replaces the extension list.

    Empty array clears all previously-selected extensions. Omit this field to leave
    extensions unchanged.
    """

    fill_rate_per_minute: int
    """If provided, replaces the percentage of the pool to fill per minute.

    The cap is 25 for most organizations but can be raised per-organization, so only
    the lower bound is enforced here.
    """

    headless: bool
    """If provided, replaces whether browsers launch using a headless image."""

    kiosk_mode: bool
    """If provided, replaces whether browsers launch in kiosk mode."""

    memory: Literal["1GiB", "2GiB", "4GiB", "8GiB", "16GiB"]
    """
    Memory requested for newly-warmed browsers in this pool: 1GiB, 2GiB, or 4GiB for
    headless, 8GiB or 16GiB for headful. Existing browsers retain their original
    allocation. Use discard_all_idle to replace idle browsers.
    """

    name: str
    """If provided, replaces the pool name.

    Empty string is a no-op; the pool name cannot be cleared or reset to empty once
    assigned.
    """

    network: BrowserNetworkConfigParam
    """If provided, replaces the pool's network configuration.

    Omit to leave the existing configuration unchanged; an empty object ({}) removes
    it, while network: {private_hosts: []} or network: {proxy_routes: []} sets an
    explicit empty list; allowed_hosts must be non-empty when supplied. Egress
    allowlists and proxy routes require proxy-v3; the pool will not provision
    browsers through Envoy if proxy-v3 is unavailable. Changing allowed_hosts
    automatically replaces idle browsers. Leased browsers retain their allowlist
    until release, when it is reset to the current pool baseline or the browser is
    replaced if it cannot safely receive that baseline. Stale browsers cannot be
    acquired. Other network fields only apply to browsers created after the update;
    existing browsers keep those fields until discarded (see discard_all_idle).
    """

    profile: Profile
    """Profile configuration for browsers in a pool.

    Provide either id or name. Profiles must be created beforehand. Unlike single
    browser sessions, pools load the profile read-only and never persist changes
    back to it, so save_changes is omitted here. Any save_changes value sent on a
    pool profile is silently ignored rather than rejected.
    """

    proxy: BrowserProxyConfigParam
    """Proxy configuration to apply to browsers warmed after the update.

    Provide exactly one of mode, id, or name. Omit to leave the current
    configuration unchanged. Cannot be combined with proxy_id. Set mode to direct to
    switch to direct egress. Set mode to auto to use Kernel's default stealth proxy
    for a pool with challenge handling enabled, or direct egress otherwise. Updating
    proxy does not change challenge handling behavior.
    """

    proxy_id: str
    """Empty string clears the previously-selected proxy.

    Omit this field to leave the proxy unchanged. Cannot be combined with proxy.
    Deprecated in favor of proxy.
    """

    refresh_on_profile_update: bool
    """
    If provided, replaces whether idle browsers are flushed when the profile the
    pool uses is updated. When the pool's profile reference is changed (including
    newly attached) and this field is omitted, it defaults to true. Re-sending the
    same profile reference leaves this setting unchanged. Clearing the profile also
    disables this setting. Requires a profile to be set on the pool.
    """

    size: int
    """If provided, replaces the number of browsers to maintain in the pool.

    The maximum size is determined by your organization's pooled sessions limit (the
    sum of all pool sizes cannot exceed your limit).
    """

    standby_idle_timeout_seconds: int
    """If provided, replaces the standby idle timeout for browsers in this pool.

    Minimum 10, maximum 300. Applies to browsers acquired after the update.
    """

    start_replay: bool
    """
    If provided, replaces whether replay recording starts automatically for future
    acquired browsers.
    """

    start_url: str
    """
    If provided, replaces the URL to navigate to when a new browser is warmed into
    the pool. Empty string clears the previously-set URL. Omit this field to leave
    it unchanged.
    """

    stealth: bool
    """If provided, replaces whether browsers launch in stealth mode.

    stealth=true without proxy or proxy_id moves a pool on direct egress to Kernel's
    default stealth proxy. Cannot be combined with challenge_handling.enabled=false.
    Deprecated in favor of challenge_handling and proxy.
    """

    telemetry: Optional[Telemetry]
    """If provided, updates the pool's telemetry configuration.

    Omit, set to null, or set to an empty object ({}) to leave the existing
    configuration unchanged. Set enabled to true to enable capture using the default
    set. Set enabled to false to clear the pool's telemetry. Provide browser
    category settings for per-category updates, merged onto the pool's current
    configuration. Only applied to browsers warmed after the update; browsers
    already in the pool keep their configuration until discarded.
    """

    timeout_seconds: int
    """
    If provided, replaces the default idle timeout in seconds for browsers acquired
    from this pool before they are destroyed. Minimum 10, maximum 259200 (72 hours).
    """

    viewport: BrowserViewport
    """Initial browser window size in pixels with optional refresh rate.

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
    """


class Profile(TypedDict, total=False):
    """Profile configuration for browsers in a pool.

    Provide either id or name. Profiles must
    be created beforehand. Unlike single browser sessions, pools load the profile read-only
    and never persist changes back to it, so save_changes is omitted here. Any save_changes
    value sent on a pool profile is silently ignored rather than rejected.
    """

    id: str
    """Profile ID to load for browsers in this pool"""

    name: str
    """Profile name to load for browsers in this pool (instead of id).

    Must be 1-255 characters, using letters, numbers, dots, underscores, or hyphens.
    """


class TelemetryExportOtlpDestination(TypedDict, total=False):
    """OTLP destination to export this session's captured telemetry to.

    Provide either id or name. Requires telemetry capture to be enabled.
    """

    id: str
    """OTLP destination ID"""

    name: str
    """OTLP destination name"""


class TelemetryExportOtlp(TypedDict, total=False):
    """
    Export captured telemetry over OTLP to one of the org's configured destinations.
    """

    destination: TelemetryExportOtlpDestination
    """OTLP destination to export this session's captured telemetry to.

    Provide either id or name. Requires telemetry capture to be enabled.
    """

    enabled: bool
    """Whether to export captured telemetry over OTLP.

    Setting destination implies enabled=true, so this only needs to be set
    explicitly to disable export (enabled=false with a destination is rejected).
    """


class TelemetryExport(TypedDict, total=False):
    """Where to export this session's captured telemetry.

    Omit to capture without exporting.
    """

    otlp: TelemetryExportOtlp
    """
    Export captured telemetry over OTLP to one of the org's configured destinations.
    """


class TelemetryStorage(TypedDict, total=False):
    """Whether to persist this session's captured telemetry to Kernel storage."""

    enabled: bool
    """Whether captured telemetry is persisted to Kernel storage.

    Defaults to true. Setting false requires an OTLP destination and cannot be
    changed after the browser is created.
    """


class Telemetry(TypedDict, total=False):
    """If provided, updates the pool's telemetry configuration.

    Omit, set to null, or set to an empty object ({}) to leave the existing configuration unchanged. Set enabled to true to enable capture using the default set. Set enabled to false to clear the pool's telemetry. Provide browser category settings for per-category updates, merged onto the pool's current configuration. Only applied to browsers warmed after the update; browsers already in the pool keep their configuration until discarded.
    """

    browser: BrowserTelemetryCategoriesConfigParam
    """Per-category capture flags.

    The operational categories (control, connection, system, captcha) are captured
    whenever telemetry is enabled; set one to enabled=false to opt out. The CDP
    categories (console, network, page, interaction), screenshot and platform are
    off by default; set enabled=true to opt in. On create, provided categories layer
    onto the default set. On update, provided categories merge onto the session's
    current config; when no telemetry is active this falls back to the default set
    (matching create). If browser is omitted or empty, the default set is used. A
    browser config that disables every category stops capture on update and starts
    no capture on create.
    """

    enabled: bool
    """Request shortcut for browser telemetry capture.

    True enables capture; with no browser category settings it captures the default
    set (control, connection, system, captcha), and any browser category settings
    are layered onto that default set. On update, enabled=true resolves the config
    fresh from the default set plus any provided categories, replacing the session's
    current selection rather than merging onto it; omit enabled to merge categories
    onto the current selection instead. False stops capture on update and starts no
    capture on create. enabled=false cannot be combined with browser category
    settings.
    """

    export: TelemetryExport
    """Where to export this session's captured telemetry.

    Omit to capture without exporting.
    """

    storage: TelemetryStorage
    """Whether to persist this session's captured telemetry to Kernel storage."""
