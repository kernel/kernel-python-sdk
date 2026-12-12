# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["EnterpriseManagedAuthUpdateParams"]


class EnterpriseManagedAuthUpdateParams(TypedDict, total=False):
    enabled: Required[bool]
    """Turning Enterprise Managed Auth off ends every access token issued through it."""
