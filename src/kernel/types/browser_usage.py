# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["BrowserUsage"]


class BrowserUsage(BaseModel):
    """Session usage metrics.

    Present on live GET detail responses when available, and on deleted sessions once usage_status is ready.
    """

    uptime_ms: int
    """Time in milliseconds the session was actively running."""

    current_memory_bytes: Optional[int] = None
    """Current guest memory usage in bytes for a running browser VM.

    Omitted for standby or deleted sessions.
    """

    peak_memory_bytes: Optional[int] = None
    """
    Peak guest memory usage in bytes observed for the browser session (per lease for
    pooled sessions; omitted when unavailable, such as sessions that entered standby
    before deletion).
    """
