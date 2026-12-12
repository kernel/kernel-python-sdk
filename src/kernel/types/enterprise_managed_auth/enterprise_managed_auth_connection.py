# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["EnterpriseManagedAuthConnection"]


class EnterpriseManagedAuthConnection(BaseModel):
    """An active enterprise single sign-on connection of the organization."""

    name: str

    sso_connection_id: str
    """The value to set as sso_connection_id on an idp issuer."""

    sso_protocol: Literal["oidc", "saml"]

    oidc_issuer: Optional[str] = None

    saml_issuer: Optional[str] = None
