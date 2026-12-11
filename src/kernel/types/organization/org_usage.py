# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from ..._models import BaseModel
from .usage_meter import UsageMeter
from .usage_period import UsagePeriod
from .usage_credits import UsageCredits
from .spending_cap_status import SpendingCapStatus

__all__ = ["OrgUsage"]


class OrgUsage(BaseModel):
    """Month-to-date organization usage, spend, credits, and spending-cap status."""

    as_of: datetime
    """Timestamp when usage and credit figures were fetched from billing.

    Usage and credit figures are cached for up to 5 minutes (contract rates refresh
    hourly and may be served stale for up to 24 hours if refresh fails); spending
    cap configuration and reached status are read live.
    """

    credits: UsageCredits
    """Active credit balance for the current billing period."""

    gross_spend_usd: str
    """
    Total month-to-date gross usage spend across all meters before credits,
    formatted as a decimal string. Excludes fixed subscription fees, taxes, and
    invoice adjustments.
    """

    meters: List[UsageMeter]
    """Month-to-date usage and gross spend broken down by meter."""

    net_spend_usd: str
    """
    Month-to-date out-of-pocket usage spend after subtracting credits applied to
    this billing period's invoices, formatted as a decimal string.
    """

    period: UsagePeriod
    """Current UTC month-to-date billing period."""

    spending_cap: Optional[SpendingCapStatus] = None
    """Configured monthly spending cap and current progress toward it."""
