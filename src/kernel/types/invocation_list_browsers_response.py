# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from .tags import Tags
from .profile import Profile
from .._models import BaseModel
from .browser_cost import BrowserCost
from .browser_proxy import BrowserProxy
from .browser_usage import BrowserUsage
from .browser_memory import BrowserMemory
from .vault_reference import VaultReference
from .browser_location import BrowserLocation
from .browser_platform import BrowserPlatform
from .browser_pool_ref import BrowserPoolRef
from .browser_fingerprint import BrowserFingerprint
from .browser_video_memory import BrowserVideoMemory
from .browser_captcha_solver import BrowserCaptchaSolver
from .browser_network_config import BrowserNetworkConfig
from .shared.browser_viewport import BrowserViewport
from .browser_challenge_handling import BrowserChallengeHandling
from .browsers.browser_telemetry_config import BrowserTelemetryConfig

__all__ = ["InvocationListBrowsersResponse", "Browser", "BrowserReplay"]


class BrowserReplay(BaseModel):
    """
    Replay recording started by `start_replay` when this browser was created or acquired. Omitted otherwise; list replays with `GET /browsers/{id_or_name}/replays`.
    """

    replay_id: str
    """Unique identifier for the replay recording."""

    finished_at: Optional[datetime] = None
    """Timestamp when replay finished"""

    replay_view_url: Optional[str] = None
    """URL for viewing the replay recording."""

    started_at: Optional[datetime] = None
    """Timestamp when replay started"""


class Browser(BaseModel):
    captcha_solver: BrowserCaptchaSolver
    """Deprecated alias of challenge_handling. Always reports the same value."""

    cdp_ws_url: str
    """Websocket URL for Chrome DevTools Protocol connections to the browser session"""

    created_at: datetime
    """When the browser session was created."""

    headless: bool
    """Whether the browser session is running in headless mode."""

    memory: BrowserMemory
    """Memory allocated to the browser session."""

    region: Literal["us-east", "us-west", "eu-west", "ap-southeast"]
    """Geographic region of the browser session. Fixed once the session is created."""

    session_id: str
    """Unique identifier for the browser session"""

    stealth: bool
    """
    Whether the browser session has challenge handling enabled, in which case
    proxy.mode=auto uses Kernel's default stealth proxy. A browser created with only
    challenge_handling reports true with proxy.mode=direct. Deprecated in favor of
    challenge_handling and proxy.
    """

    timeout_seconds: int
    """The number of seconds of inactivity before the browser session is terminated."""

    webdriver_ws_url: str
    """Websocket URL for WebDriver BiDi connections to the browser session"""

    base_url: Optional[str] = None
    """Metro-API HTTP base URL for this browser session."""

    browser_live_view_url: Optional[str] = None
    """Remote URL for live viewing the browser session.

    Only available for non-headless browsers.
    """

    challenge_handling: Optional[BrowserChallengeHandling] = None
    """Automatic challenge handling configuration, including CAPTCHA solving."""

    chrome_policy: Optional[Dict[str, object]] = None
    """
    Custom Chrome enterprise policy overrides that were applied to this browser
    session, if any. Echoed back for verification. Keys are Chrome enterprise policy
    names.
    """

    cost: Optional[BrowserCost] = None
    """Provisional browser-session usage cost.

    Present only on GET detail responses requested with include_cost=true; omitted
    otherwise and from list and other browser responses.
    """

    deleted_at: Optional[datetime] = None
    """When the browser session was soft-deleted. Only present for deleted sessions."""

    fingerprint: Optional[BrowserFingerprint] = None
    """Fingerprint applied to this browser session.

    Omitted when the session was created without one.
    """

    gpu: Optional[bool] = None
    """
    Whether GPU acceleration is enabled for the browser session (only supported for
    headful sessions).
    """

    kiosk_mode: Optional[bool] = None
    """Whether the browser session is running in kiosk mode."""

    leased_at: Optional[datetime] = None
    """When the pooled browser session was last leased.

    Only present for leased pooled sessions.
    """

    location: Optional[BrowserLocation] = None
    """Effective browser timezone and locale with per-field provenance."""

    name: Optional[str] = None
    """Human-readable name of the browser session, if one was set at creation."""

    network: Optional[BrowserNetworkConfig] = None
    """Network configuration the session was created with, if any.

    Omitted when the session has no network configuration.
    """

    platform: Optional[BrowserPlatform] = None
    """Host platform for the browser session. Absent means linux."""

    pool: Optional[BrowserPoolRef] = None
    """Browser pool this session was acquired from, if any."""

    profile: Optional[Profile] = None
    """Browser profile metadata."""

    profile_save_changes: Optional[bool] = None
    """
    Whether changes made during this browser session are saved back to its profile
    when the session ends. Omitted when no profile is attached.
    """

    proxy: Optional[BrowserProxy] = None
    """Resolved proxy configuration for this browser session."""

    proxy_id: Optional[str] = None
    """ID of the proxy associated with this browser session, if any.

    Deprecated in favor of proxy.
    """

    replay: Optional[BrowserReplay] = None
    """
    Replay recording started by `start_replay` when this browser was created or
    acquired. Omitted otherwise; list replays with
    `GET /browsers/{id_or_name}/replays`.
    """

    standby_idle_timeout_seconds: Optional[int] = None
    """
    Seconds the browser waits after its last connection closes before entering
    standby. Omitted when the browser uses the platform default.
    """

    start_url: Optional[str] = None
    """URL the session was most recently asked to navigate to, if any.

    Recorded for debugging. Navigation is fire-and-forget — the URL is dispatched to
    the browser without waiting for it to load, and any errors (DNS failure, bad
    status, timeout) are silently dropped. Captures what was requested, not what the
    browser actually loaded.
    """

    tags: Optional[Tags] = None
    """User-defined key-value tags that were set on this browser session, if any.

    Echoed back when present.
    """

    telemetry: Optional[BrowserTelemetryConfig] = None
    """Active telemetry configuration for the session, if any."""

    usage: Optional[BrowserUsage] = None
    """Session usage metrics.

    Present on live GET detail responses when available, and on deleted sessions
    once usage_status is ready.
    """

    usage_status: Optional[Literal["pending", "ready"]] = None
    """Whether final usage billing is still pending or complete.

    Only present for deleted sessions.
    """

    vaults: Optional[List[VaultReference]] = None
    """Vaults linked when the browser session was created."""

    video_memory: Optional[BrowserVideoMemory] = None
    """Video memory (VRAM) of the GPU browser session. Only present when gpu is true."""

    viewport: Optional[BrowserViewport] = None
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


class InvocationListBrowsersResponse(BaseModel):
    browsers: List[Browser]
