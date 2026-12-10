# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel
from .managed_auth_phase import ManagedAuthPhase
from .managed_auth_health_check_result import ManagedAuthHealthCheckResult
from .managed_auth_health_check_evidence import ManagedAuthHealthCheckEvidence

__all__ = ["ManagedAuthTimelineEvent"]


class ManagedAuthTimelineEvent(BaseModel):
    """
    A single event in an auth connection's history — a login attempt, an automatic re-auth attempt, or a health check.
    """

    id: str
    """Identifier of the underlying login/reauth session or health check."""

    status: Literal["IN_PROGRESS", "SUCCESS", "EXPIRED", "CANCELED", "FAILED", "AUTHENTICATED", "NEEDS_AUTH"]
    """Outcome of the event.

    For login/reauth events this is the flow status (IN_PROGRESS, SUCCESS, EXPIRED,
    CANCELED, FAILED). For health_check events this is the connection status after
    the check (AUTHENTICATED or NEEDS_AUTH); INCONCLUSIVE and transient FAILED
    checks retain the prior status rather than confirming authentication, so check
    `result` for the verdict.
    """

    timestamp: datetime
    """When the event occurred."""

    type: Literal["login", "reauth", "health_check"]
    """The kind of event.

    "login" and "reauth" are authentication attempts; "health_check" is a periodic
    session-validity check.
    """

    browser_session_id: Optional[str] = None
    """Browser session that produced the event, if one was created."""

    completed_at: Optional[datetime] = None
    """When the login/reauth attempt first reached a terminal status.

    Stable across retries and subsequent cleanup writes. Absent for in-progress
    attempts, health checks, and historical attempts without a recorded completion
    time.
    """

    error_code: Optional[str] = None
    """Machine-readable error code from ManagedAuthErrorCode.

    Present when an attempt or health check failed or expired.
    """

    error_detail: Optional[str] = None
    """Scrubbed 1-sentence UI-blocker reason. Omitted for BAA and ZDR organizations."""

    error_message: Optional[str] = None
    """Human-readable error message.

    Present when a login/reauth event failed or expired.
    """

    evidence: Optional[ManagedAuthHealthCheckEvidence] = None
    """Strongest visible session evidence reported by the health-check verifier."""

    page_url: Optional[str] = None
    """
    Stripped page URL where the attempt stopped or health check ran (query and
    fragment removed; host-only for BAA and ZDR organizations).
    """

    phase: Optional[ManagedAuthPhase] = None
    """Phase of a managed auth attempt where it stopped."""

    previous_status: Optional[Literal["AUTHENTICATED", "NEEDS_AUTH"]] = None
    """The session state observed before this event.

    Present for health_check events that recorded a prior state.
    """

    replay_id: Optional[str] = None
    """
    Replay recording ID for the event's browser session, if session recording was
    enabled.
    """

    result: Optional[ManagedAuthHealthCheckResult] = None
    """
    Verifier outcome for a managed auth health check, separate from connection
    status changes.
    """

    step: Optional[
        Literal[
            "INITIALIZED",
            "DISCOVERING",
            "AWAITING_INPUT",
            "AWAITING_EXTERNAL_ACTION",
            "AWAITING_HUMAN_INTERVENTION",
            "SUBMITTING",
            "COMPLETED",
            "EXPIRED",
        ]
    ] = None
    """The step the flow reached. Present for login/reauth events."""

    telemetry_captured: Optional[bool] = None
    """Whether browser telemetry capture started for this event's browser session."""

    updated_at: Optional[datetime] = None
    """When the event was last updated. Present for login/reauth events."""

    website_error: Optional[str] = None
    """Visible error message from the website (e.g., 'Incorrect password').

    Present when the website displayed an error during the attempt.
    """
