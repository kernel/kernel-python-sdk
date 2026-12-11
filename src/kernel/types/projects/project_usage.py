# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from ..._models import BaseModel
from ..organization.usage_meter import UsageMeter
from ..organization.usage_period import UsagePeriod
from ..organization.spending_cap_status import SpendingCapStatus

__all__ = ["ProjectUsage"]


class ProjectUsage(BaseModel):
    """Month-to-date project usage, spend, and spending-cap status."""

    as_of: datetime
    """Timestamp when usage figures were fetched from billing.

    Usage figures are cached for up to 5 minutes (contract rates refresh hourly and
    may be served stale for up to 24 hours if refresh fails); spending cap
    configuration and reached status are read live.
    """

    gross_spend_usd: str
    """
    Total month-to-date gross usage spend attributed to this project across all
    meters before organization credits, formatted as a decimal string.
    """

    meters: List[UsageMeter]
    """Month-to-date project usage and gross spend broken down by meter."""

    org_spending_cap_reached: bool
    """
    Whether the organization-wide spending cap has been reached in the current
    billing period. When true, billable write operations in this project are blocked
    even if the project cap is not reached.
    """

    period: UsagePeriod
    """Current UTC month-to-date billing period."""

    project_id: str
    """Resolved project ID."""

    spending_cap: Optional[SpendingCapStatus] = None
    """Configured monthly spending cap and current progress toward it."""
