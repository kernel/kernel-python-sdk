# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from .._models import BaseModel

__all__ = ["EnterpriseManagedAuthSettings"]


class EnterpriseManagedAuthSettings(BaseModel):
    available: bool
    """Whether this deployment exchanges identity assertions.

    When false, settings can be prepared but no assertion is accepted yet.
    """

    enabled: bool
    """Whether the organization accepts identity assertions from its trusted issuers."""

    org_id: str
    """The organization's ID.

    Enter it where an issuer asks for Kernel's tenant ID; an assertion that carries
    aud_tenant is accepted only when it equals this value.
    """

    updated_at: Optional[datetime] = None
    """When the settings last changed, or null when they were never changed."""
