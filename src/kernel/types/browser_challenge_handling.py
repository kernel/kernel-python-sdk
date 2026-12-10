# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["BrowserChallengeHandling"]


class BrowserChallengeHandling(BaseModel):
    """Automatic challenge handling configuration, including CAPTCHA solving."""

    enabled: bool
    """Whether the browser automatically handles challenges such as CAPTCHAs."""
