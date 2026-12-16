# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["BrowserLocationRequestParam"]


class BrowserLocationRequestParam(TypedDict, total=False):
    locale: str
    """Supported canonical BCP 47 locale override for this session."""

    timezone: str
    """IANA timezone override for this session."""
