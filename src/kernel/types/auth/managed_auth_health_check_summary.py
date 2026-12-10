# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel
from .managed_auth_health_check_result import ManagedAuthHealthCheckResult
from .managed_auth_health_check_evidence import ManagedAuthHealthCheckEvidence

__all__ = ["ManagedAuthHealthCheckSummary"]


class ManagedAuthHealthCheckSummary(BaseModel):
    """Latest recorded health check for an auth connection."""

    id: str
    """Identifier of the health check record."""

    at: datetime
    """When the health check ran."""

    status: Literal["AUTHENTICATED", "NEEDS_AUTH"]
    """
    Connection status after the health check (AUTHENTICATED or NEEDS_AUTH).
    INCONCLUSIVE and transient FAILED checks retain the connection's prior status
    (including AUTHENTICATED), while terminal configuration failures set NEEDS_AUTH;
    check `result` for the check outcome.
    """

    error_code: Optional[str] = None
    """Canonical error code when result is FAILED."""

    evidence: Optional[ManagedAuthHealthCheckEvidence] = None
    """Strongest visible session evidence reported by the health-check verifier."""

    page_url: Optional[str] = None
    """
    Stripped page URL checked (query and fragment removed; host-only for BAA and ZDR
    organizations).
    """

    replay_id: Optional[str] = None
    """
    Replay recording ID for the health check browser session, if recording was
    enabled.
    """

    result: Optional[ManagedAuthHealthCheckResult] = None
    """
    Verifier outcome for a managed auth health check, separate from connection
    status changes.
    """
