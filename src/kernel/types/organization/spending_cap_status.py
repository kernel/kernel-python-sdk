# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from ..._models import BaseModel

__all__ = ["SpendingCapStatus"]


class SpendingCapStatus(BaseModel):
    """Configured monthly spending cap and current progress toward it."""

    limit_usd: str
    """Configured monthly spending cap in USD, formatted as a decimal string."""

    percent_used: float
    """Percentage of the spending cap consumed.

    May exceed 100 if usage accrued while enforcement took effect.
    """

    reached: bool
    """Whether this spending cap has been reached in the current billing period.

    When true, billable write operations are blocked until the cap is increased or
    the next UTC month begins.
    """

    reached_at: Optional[datetime] = None
    """
    Timestamp when the cap was reached in the current billing period, or null if not
    reached.
    """

    used_usd: str
    """
    Current month-to-date USD spend counted against this cap (gross usage spend
    minus the cap's configured credit offset for organization caps, matching
    spending-cap alert enforcement; gross usage spend for project caps), formatted
    as a decimal string.
    """
