# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["BrowserBandwidthParam"]


class BrowserBandwidthParam(TypedDict, total=False):
    """Network bandwidth limits for a browser, in megabits per second.

    A limit can only be lowered from the default of 300; set 300 to return to the default. Omit a field to leave that direction unchanged.
    """

    download_mbps: int
    """Download limit (internet to browser) in megabits per second."""

    upload_mbps: int
    """Upload limit (browser to internet) in megabits per second."""
