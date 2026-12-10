# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["BrowserChallengeHandlingParam"]


class BrowserChallengeHandlingParam(TypedDict, total=False):
    """Automatic challenge handling configuration, including CAPTCHA solving."""

    enabled: Required[bool]
    """Whether the browser automatically handles challenges such as CAPTCHAs."""
