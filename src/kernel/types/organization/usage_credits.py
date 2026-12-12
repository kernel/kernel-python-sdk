# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["UsageCredits"]


class UsageCredits(BaseModel):
    """Active credit balance for the current billing period."""

    allowance_usd: str
    """
    Total USD credit allowance active for the current period
    (`used_usd + remaining_usd`), formatted as a decimal string.
    """

    remaining_usd: str
    """Remaining active USD credit balance, formatted as a decimal string."""

    used_usd: str
    """
    Cumulative USD credits consumed across active credit grants' lifespans,
    formatted as a decimal string. For multi-month grants this includes draws from
    prior billing periods, so `gross_spend_usd - net_spend_usd` (which deducts only
    credits applied to this period's invoices) may be smaller than
    `credits.used_usd`.
    """
