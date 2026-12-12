# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["EnterpriseManagedAuthPermissionOption"]


class EnterpriseManagedAuthPermissionOption(BaseModel):
    default: bool
    """Whether a new issuer starts with the option selected."""

    key: str

    label: str

    requires: Optional[str] = None
    """
    Key of the option that must also be selected, for an option that adds to
    another.
    """
