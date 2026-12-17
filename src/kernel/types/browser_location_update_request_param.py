# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["BrowserLocationUpdateRequestParam"]


class BrowserLocationUpdateRequestParam(TypedDict, total=False):
    """
    Omit a field to keep its override, set a string to replace it, or set `null` to clear it and use the session's proxy-derived value if available, otherwise the browser region default.
    """

    locale: Optional[str]
    """Supported canonical BCP 47 locale override for this session."""

    timezone: Optional[str]
    """IANA timezone override for this session."""
