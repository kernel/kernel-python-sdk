# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .browser_event_source import BrowserEventSource

__all__ = ["BrowserPageCrashedEvent", "Data"]


class Data(BaseModel):
    target_id: str
    """CDP target identifier of the crashed page."""

    target_type: Literal["page", "iframe", "worker", "background_page", "service_worker", "shared_worker", "other"]
    """CDP target type of the page that produced the event."""

    url: str
    """URL the page was on when its renderer process crashed."""

    error_code: Optional[int] = None
    """
    Termination error code reported by Chrome's CDP Target.targetCrashed event (on
    Linux, typically a POSIX signal number such as 9 for SIGKILL, 11 for SIGSEGV, or
    15 for SIGTERM, or 0 when Chrome does not report a specific code). Absent when
    Chrome does not emit Target.targetCrashed for the target.
    """

    status: Optional[str] = None
    """
    Termination status reported by Chrome's CDP Target.targetCrashed event (for
    example, `crashed`, `killed`, or `oom`). Absent when Chrome does not report a
    termination status for the target (such as worker targets that only emit
    Inspector.targetCrashed).
    """


class BrowserPageCrashedEvent(BaseModel):
    """
    A page's renderer process crashed (an "Aw, Snap!" failure) while the browser process itself stayed alive. Carries `target_id` and `target_type` on `source.metadata`, along with `cdp_session_id` when a CDP session is attached to the target. Captured only while the `page` category is enabled.
    """

    category: Literal["page"]

    source: BrowserEventSource
    """Provenance metadata identifying which producer emitted the event."""

    ts: int
    """Event timestamp in Unix microseconds."""

    type: Literal["page_crashed"]

    data: Optional[Data] = None

    truncated: Optional[bool] = None
    """True if the data field was truncated due to size limits."""
