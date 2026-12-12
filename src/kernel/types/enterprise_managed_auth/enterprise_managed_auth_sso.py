# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["EnterpriseManagedAuthSSO"]


class EnterpriseManagedAuthSSO(BaseModel):
    """
    The enterprise connection an idp issuer's members sign in through and the subject namespace of that connection.
    """

    sso_connection_id: str
    """ID of the organization's enterprise single sign-on connection."""

    sso_protocol: Literal["oidc", "saml"]

    oidc_issuer: Optional[str] = None
    """OpenID Connect issuer of the connection. Present for oidc."""

    saml_issuer: Optional[str] = None
    """Entity ID of the SAML identity provider. Present for saml."""

    saml_name_qualifier: Optional[str] = None
    """NameQualifier the provider sends, when it sends one."""

    saml_nameid_format: Optional[str] = None
    """NameID format the provider sends. Present for saml."""

    saml_sp_name_qualifier: Optional[str] = None
    """SPNameQualifier the provider sends, when it sends one."""
