# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import TypedDict

from .tags_param import TagsParam
from .vault_reference_param import VaultReferenceParam
from .shared_params.browser_profile import BrowserProfile
from .browser_location_request_param import BrowserLocationRequestParam
from .browsers.browser_telemetry_categories_config_param import BrowserTelemetryCategoriesConfigParam

__all__ = [
    "BrowserPoolAcquireParams",
    "Telemetry",
    "TelemetryExport",
    "TelemetryExportOtlp",
    "TelemetryExportOtlpDestination",
    "TelemetryStorage",
]


class BrowserPoolAcquireParams(TypedDict, total=False):
    acquire_timeout_seconds: int
    """Maximum number of seconds to wait for a browser to be available.

    Defaults to the calculated time it would take to fill the pool at the currently
    configured fill rate.
    """

    location: BrowserLocationRequestParam
    """
    Optional timezone and locale overrides to apply before returning the acquired
    browser. Each omitted field keeps the browser's current location (the pool
    proxy's configured geography when available, otherwise the browser region
    default). Like viewport and cookies, a browser released back to the pool with
    reuse keeps its location.
    """

    name: str
    """
    Optional human-readable name for the acquired browser session, used to find it
    later in the dashboard. Must be unique among active sessions within the pool's
    project. Applies to this lease only and is cleared when the browser is released
    back to the pool.
    """

    profile: BrowserProfile
    """Profile selection for the browser session.

    Provide either id or name. If specified, the matching profile will be loaded
    into the browser session. Profiles must be created beforehand.
    """

    start_replay: bool
    """Start replay recording immediately for the acquired browser.

    Omit to use the pool's configured default.
    """

    start_url: str
    """Optional URL to navigate the acquired browser to.

    Overrides the pool's start_url for this acquire only. Best-effort: failures to
    navigate do not fail the acquire.
    """

    tags: TagsParam
    """
    Optional user-defined key-value tags for the acquired browser session, used to
    find and group sessions later. Applies to this lease only and are cleared when
    the browser is released back to the pool. Up to 50 pairs.
    """

    telemetry: Optional[Telemetry]
    """Telemetry override for the acquired browser, applied to this lease only.

    Merges onto the browser's current (pool-inherited) telemetry using the same
    per-category semantics as PATCH /browsers: provided categories override the
    current configuration, omitted categories are inherited. Set enabled to true to
    resolve the config fresh from the default set, or enabled to false to stop
    capture. When the browser is released back to the pool with reuse, its telemetry
    is reset to the pool's baseline, so the override does not carry over to the next
    lease.
    """

    vaults: Iterable[VaultReferenceParam]
    """Project-scoped vaults to link to the acquired browser session.

    Links are immutable for the rest of the lease. A browser acquired with vaults is
    destroyed and replaced on release instead of being reused, so vault-filled state
    cannot leak into another lease.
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
    """Telemetry override for the acquired browser, applied to this lease only.

    Merges onto the browser's current (pool-inherited) telemetry using the same per-category semantics as PATCH /browsers: provided categories override the current configuration, omitted categories are inherited. Set enabled to true to resolve the config fresh from the default set, or enabled to false to stop capture. When the browser is released back to the pool with reuse, its telemetry is reset to the pool's baseline, so the override does not carry over to the next lease.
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
