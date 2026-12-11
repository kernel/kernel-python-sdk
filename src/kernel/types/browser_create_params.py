# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable, Optional
from typing_extensions import Literal, TypedDict

from .tags_param import TagsParam
from .browser_video_memory import BrowserVideoMemory
from .vault_reference_param import VaultReferenceParam
from .browser_memory_request import BrowserMemoryRequest
from .browser_platform_param import BrowserPlatformParam
from .browser_bandwidth_param import BrowserBandwidthParam
from .browser_fingerprint_param import BrowserFingerprintParam
from .browser_proxy_config_param import BrowserProxyConfigParam
from .browser_captcha_solver_param import BrowserCaptchaSolverParam
from .browser_network_config_param import BrowserNetworkConfigParam
from .shared_params.browser_profile import BrowserProfile
from .browser_location_request_param import BrowserLocationRequestParam
from .shared_params.browser_viewport import BrowserViewport
from .shared_params.browser_extension import BrowserExtension
from .browser_challenge_handling_param import BrowserChallengeHandlingParam
from .browsers.browser_telemetry_categories_config_param import BrowserTelemetryCategoriesConfigParam

__all__ = [
    "BrowserCreateParams",
    "Telemetry",
    "TelemetryExport",
    "TelemetryExportOtlp",
    "TelemetryExportOtlpDestination",
    "TelemetryStorage",
]


class BrowserCreateParams(TypedDict, total=False):
    bandwidth: BrowserBandwidthParam
    """Lower the browser's network bandwidth limits.

    Omit to use the default limits. Can be changed later with PATCH
    /browsers/{id_or_name}. Not supported on macOS browsers. The limits are not
    returned in browser responses.
    """

    captcha_solver: BrowserCaptchaSolverParam
    """Deprecated alias of challenge_handling.

    Cannot be combined with a different challenge_handling value.
    """

    challenge_handling: BrowserChallengeHandlingParam
    """Automatic challenge handling, including CAPTCHA solving.

    Disabled by default. Enabling it does not select a proxy: when proxy is omitted,
    the browser uses direct egress unless stealth=true.
    """

    chrome_policy: Dict[str, object]
    """Custom Chrome enterprise policy overrides applied to this browser session.

    Keys are Chrome enterprise policy names; values must match their expected types.
    Blocked: kernel-managed policies (extensions, proxy, CDP/automation). See
    https://chromeenterprise.google/policies/
    """

    extensions: Iterable[BrowserExtension]
    """List of browser extensions to load into the session.

    Provide each by id or name.
    """

    fingerprint: BrowserFingerprintParam
    """
    Closed beta: contact Kernel to enable fingerprint overrides for your
    organization. Overrides browser attributes presented to websites for this
    session. Supports linux and macos and requires challenge_handling.enabled=true,
    headless=false, gpu=false, and default memory. Omit to preserve the default
    browser behavior.
    """

    gpu: bool
    """If true, enables GPU acceleration for the browser session.

    Requires Start-Up or Enterprise plan, headless=false, and region=us-east.
    """

    headless: bool
    """If true, launches the browser using a headless image (no VNC/GUI).

    Defaults to false.
    """

    invocation_id: str
    """action invocation ID"""

    kiosk_mode: bool
    """
    If true, launches the browser in kiosk mode to hide address bar and tabs in live
    view.
    """

    location: BrowserLocationRequestParam
    """Optional session-only timezone and locale overrides.

    Each omitted field uses the default for the browser's region. start_url opens
    once the location applies.
    """

    memory: BrowserMemoryRequest
    """Memory for a non-GPU browser.

    Headless: 1GiB (default), 2GiB, or 4GiB. Headful: 8GiB (default) or 16GiB.
    """

    name: str
    """
    Optional human-readable name for the browser session, used to find it later in
    the dashboard. Must be unique among active sessions within the project. Can be
    changed later via PATCH /browsers/{id_or_name}.
    """

    network: BrowserNetworkConfigParam
    """Network configuration for the browser session.

    Only allowed_hosts can be changed after creation, with PATCH
    /browsers/{id_or_name}.
    """

    platform: BrowserPlatformParam
    """Host platform for the browser.

    Omit it, or set `os` to `linux`, for a Linux browser. This is the operating
    system the browser runs on; `fingerprint.os` only changes what a Linux browser
    reports to websites. macOS browsers require an active Start-Up or Enterprise
    plan (including Start-Up trials); other plans get 403 `insufficient_plan`. macOS
    browsers are headful and run only in `us-east`. Requests can return 503
    `platform_unavailable` when no macOS capacity is configured. A macOS request
    that sets `headless: true`, `memory`, `gpu`, `video_memory`, `profile`,
    `fingerprint`, `bandwidth`, `standby_idle_timeout_seconds`, or a region other
    than `us-east` returns 400 `unsupported_configuration`, listing those fields in
    `unsupported_fields`. Browser locale and timezone overrides do not change
    placement.
    """

    profile: BrowserProfile
    """Profile selection for the browser session.

    Provide either id or name. If specified, the matching profile will be loaded
    into the browser session. Profiles must be created beforehand.
    """

    proxy: BrowserProxyConfigParam
    """Proxy configuration for the browser session.

    Provide exactly one of mode, id, or name. Cannot be combined with proxy_id. Omit
    to use direct egress, or Kernel's default stealth proxy when stealth=true. Set
    mode to direct to force direct egress. Set mode to auto to use Kernel's default
    stealth proxy when challenge_handling.enabled=true, or direct egress otherwise.
    Select id or name to use that proxy. Proxy selection does not change challenge
    handling behavior.
    """

    proxy_id: str
    """Optional proxy to associate to the browser session.

    Must reference a proxy in the same project as the browser session. Deprecated in
    favor of proxy.
    """

    region: Literal["us-east", "us-west", "eu-west", "ap-southeast"]
    """Geographic region for the browser session.

    It is fixed once the session is created. Region selection requires a Start-Up or
    Enterprise plan, defaults to us-east when omitted on create.
    """

    standby_idle_timeout_seconds: int
    """
    Seconds the browser waits after its last connection (CDP, WebDriver, or live
    view) closes before entering standby. A shorter value reduces billed idle time
    for bursty workloads; a longer value keeps the browser awake between closely
    spaced connections. Defaults to the platform default when omitted. Minimum
    allowed is 10 seconds. Maximum allowed is 300 seconds. Not supported with
    gpu=true or on macOS. Can be changed later via PATCH /browsers/{id_or_name}.
    """

    start_replay: bool
    """Start replay recording as part of creating this browser session."""

    start_url: str
    """Optional URL to open when the browser session is created.

    Navigation is best-effort, so navigation failures do not prevent the session
    from being created.
    """

    stealth: bool
    """
    If true, enables challenge handling and, when proxy is omitted, uses Kernel's
    default stealth proxy. Defaults to false. Equivalent to
    challenge_handling.enabled=true with proxy.mode=auto. Cannot be combined with
    challenge_handling.enabled=false. Deprecated in favor of challenge_handling and
    proxy.
    """

    tags: TagsParam
    """
    Optional user-defined key-value tags for the browser session, used to find and
    group sessions later. Can be changed later via PATCH /browsers/{id_or_name}. Up
    to 50 pairs.
    """

    telemetry: Optional[Telemetry]
    """Telemetry configuration for the browser session.

    Set enabled to true to start capture using VM defaults, or provide browser
    category settings. If omitted, null, set to an empty object ({}), set to
    enabled: false without browser category settings, or all four categories are
    explicitly disabled, capture is not started.
    """

    timeout_seconds: int
    """The number of seconds of inactivity before the browser session is terminated.

    Activity includes CDP connections and live view connections. Defaults to 60
    seconds. Minimum allowed is 10 seconds. Maximum allowed is 259200 (72 hours). We
    check for inactivity every 5 seconds, so the actual timeout behavior you will
    see is +/- 5 seconds around the specified value.
    """

    vaults: Iterable[VaultReferenceParam]
    """Project-scoped vaults to link to the browser session.

    Links are immutable after creation.
    """

    video_memory: BrowserVideoMemory
    """Video memory (VRAM) for a GPU browser session.

    Requires gpu=true. Defaults to 3GiB, which comes with 4 vCPU and 6GiB memory.
    6GiB comes with 8 vCPU and 12GiB memory. 2GiB and 4GiB are deprecated aliases
    for 3GiB and 6GiB.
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
    """Telemetry configuration for the browser session.

    Set enabled to true to start capture using VM defaults, or provide browser category settings. If omitted, null, set to an empty object ({}), set to enabled: false without browser category settings, or all four categories are explicitly disabled, capture is not started.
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
