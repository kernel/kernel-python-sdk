# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["UsageMeter"]


class UsageMeter(BaseModel):
    """Month-to-date usage and gross spend for a single billable meter."""

    meter: Literal["browser_uptime", "browser_uptime_gpu", "invocations"]
    """Billable meter identifier."""

    quantity: float
    """Total metered quantity accrued during the period."""

    spend_usd: str
    """Gross USD spend for this meter before credits, formatted as a decimal string."""

    unit: Literal["gb_seconds"]
    """Unit of measurement for `quantity`."""
