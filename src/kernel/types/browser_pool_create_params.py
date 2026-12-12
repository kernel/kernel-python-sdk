# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

from .browser_memory_request import BrowserMemoryRequest
from .browser_proxy_config_param import BrowserProxyConfigParam
from .browser_captcha_solver_param import BrowserCaptchaSolverParam
from .browser_network_config_param import BrowserNetworkConfigParam
from .shared_params.browser_viewport import BrowserViewport
from .shared_params.browser_extension import BrowserExtension
from .browser_challenge_handling_param import BrowserChallengeHandlingParam
from .browsers.browser_telemetry_categories_config_param import BrowserTelemetryCategoriesConfigParam

__all__ = [
    "BrowserPoolCreateParams",
    "Profile",
    "Telemetry",
    "TelemetryExport",
    "TelemetryExportOtlp",
    "TelemetryExportOtlpDestination",
    "TelemetryStorage",
]


class BrowserPoolCreateParams(TypedDict, total=False):
    size: Required[int]
    """Number of browsers to maintain in the pool.

    The maximum size is determined by your organization's pooled sessions limit (the
    sum of all pool sizes cannot exceed your limit).
    """

    captcha_solver: BrowserCaptchaSolverParam
    """Deprecated alias of challenge_handling.

    Cannot be combined with a different challenge_handling value.
    """

    challenge_handling: BrowserChallengeHandlingParam
    """
    Automatic challenge handling, including CAPTCHA solving, for browsers in this
    pool. Disabled by default. Enabling it does not select a proxy: when proxy and
    proxy_id are omitted, browsers use direct egress unless stealth=true. Set
    proxy.mode=auto for Kernel's default stealth proxy.
    """

    chrome_policy: Dict[str, object]
    """Custom Chrome enterprise policy overrides applied to all browsers in this pool.

    Keys are Chrome enterprise policy names; values must match their expected types.
    Blocked: kernel-managed policies (extensions, proxy, CDP/automation). See
    https://chromeenterprise.google/policies/ The serialized JSON payload is capped
    at 5 MiB.
    """

    extensions: Iterable[BrowserExtension]
    """List of browser extensions to load into the session.

    Provide each by id or name.
    """

    fill_rate_per_minute: int
    """Percentage of the pool to fill per minute.

    Defaults to 25. The cap is 25 for most organizations but can be raised
    per-organization, so only the lower bound is enforced here.
    """

    headless: bool
    """If true, launches the browser using a headless image. Defaults to false."""

    kiosk_mode: bool
    """
    If true, launches the browser in kiosk mode to hide address bar and tabs in live
    view. Defaults to false.
    """

    memory: BrowserMemoryRequest
    """Memory for browsers in this pool.

    Headless: 1GiB (default), 2GiB, or 4GiB. Headful: 8GiB (default) or 16GiB.
    """

    name: str
    """Optional name for the browser pool. Must be unique within the project."""

    network: BrowserNetworkConfigParam
    """Network configuration applied to browsers in this pool.

    Egress allowlists and proxy routes require proxy-v3; the pool will not provision
    browsers through Envoy if proxy-v3 is unavailable.
    """

    profile: Profile
    """Profile configuration for browsers in a pool.

    Provide either id or name. Profiles must be created beforehand. Unlike single
    browser sessions, pools load the profile read-only and never persist changes
    back to it, so save_changes is omitted here. Any save_changes value sent on a
    pool profile is silently ignored rather than rejected.
    """

    proxy: BrowserProxyConfigParam
    """Proxy configuration for browsers in this pool.

    Provide exactly one of mode, id, or name. Cannot be combined with proxy_id. Omit
    to use direct egress, or Kernel's default stealth proxy when stealth=true. Set
    mode to direct to force direct egress. Set mode to auto to use Kernel's default
    stealth proxy when challenge_handling.enabled=true, or direct egress otherwise.
    Select id or name to use that proxy. Proxy selection does not change challenge
    handling behavior.
    """

    proxy_id: str
    """Optional proxy to associate to browsers in this pool.

    Must reference a proxy in the same project as the pool. Cannot be combined with
    proxy. Deprecated in favor of proxy.
    """

    refresh_on_profile_update: bool
    """
    When true, flush idle browsers when the profile the pool uses is updated, so
    pool browsers pick up the latest profile data. When a profile is provided during
    creation, this defaults to true. Requires a profile to be set on the pool.
    """

    region: Literal["us-east", "us-west", "eu-west", "ap-southeast"]
    """Geographic region for the browser pool.

    It is fixed once the pool is created. Region selection requires a Start-Up or
    Enterprise plan, defaults to us-east when omitted on create.
    """

    standby_idle_timeout_seconds: int
    """
    Seconds a browser acquired from this pool waits after its last connection closes
    before entering standby. Defaults to the platform default when omitted. Minimum
    10, maximum 300. Idle browsers in the pool use the platform default, and a
    released browser returns to it. An acquired browser can override the pool's
    value with PATCH /browsers/{id_or_name}.
    """

    start_replay: bool
    """Start replay recording automatically when a browser is acquired from this pool."""

    start_url: str
    """Optional URL to navigate to when a new browser is warmed into the pool.

    Best-effort: failures to navigate do not fail pool fill. Only applied to
    newly-warmed browsers; browsers reused via release/acquire keep whatever URL the
    previous lease left them on. Accepts any URL Chromium can resolve, including
    chrome:// pages.
    """

    stealth: bool
    """
    If true, enables challenge handling and, when proxy and proxy_id are omitted,
    uses Kernel's default stealth proxy. Defaults to false. Cannot be combined with
    challenge_handling.enabled=false. Deprecated in favor of challenge_handling and
    proxy.
    """

    telemetry: Optional[Telemetry]
    """Telemetry configuration applied to browsers warmed into this pool.

    Set enabled to true to start capture using the default set, or provide browser
    category settings. If omitted, null, set to an empty object ({}), set to
    enabled: false without browser category settings, or all four CDP categories are
    explicitly disabled, no telemetry is configured on the pool. Only applied to
    newly-warmed browsers.
    """

    timeout_seconds: int
    """
    Default idle timeout in seconds for browsers acquired from this pool before they
    are destroyed. Defaults to 600 seconds. Minimum 10, maximum 259200 (72 hours).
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
    """Telemetry configuration applied to browsers warmed into this pool.

    Set enabled to true to start capture using the default set, or provide browser category settings. If omitted, null, set to an empty object ({}), set to enabled: false without browser category settings, or all four CDP categories are explicitly disabled, no telemetry is configured on the pool. Only applied to newly-warmed browsers.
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
