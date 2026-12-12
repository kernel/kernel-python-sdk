# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime

from ..._models import BaseModel

__all__ = ["UsagePeriod"]


class UsagePeriod(BaseModel):
    """Current UTC month-to-date billing period."""

    end: datetime
    """
    Exclusive end of the current UTC billing period (first of the next month at
    00:00:00Z).
    """

    start: datetime
    """
    Inclusive start of the current UTC billing period (first of the month at
    00:00:00Z).
    """
