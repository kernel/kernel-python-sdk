# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["ProjectLimits"]


class ProjectLimits(BaseModel):
    concurrent_sessions_used: int
    """
    Current concurrent browsers in this project, counting active on-demand sessions
    and browser pool reservations. Compare against `max_concurrent_sessions`, or the
    organization's `default_project_max_concurrent_sessions` when this project has
    no override.
    """

    max_browser_creates_per_minute: Optional[int] = None
    """Maximum browser creations (`browsers.create()`) per minute for this project.

    Null means no project-level cap (subject to organization-level rate limits).
    """

    max_concurrent_invocations: Optional[int] = None
    """Maximum concurrent app invocations for this project.

    Null means no project-level cap.
    """

    max_concurrent_sessions: Optional[int] = None
    """
    Maximum concurrent browsers for this project, covering both on-demand sessions
    (`browsers.create()`) and browser pool reservations. Null means no project-level
    cap.
    """

    max_pooled_sessions: Optional[int] = None
    """Deprecated: pooled browsers now count toward `max_concurrent_sessions`.

    Always null.
    """
