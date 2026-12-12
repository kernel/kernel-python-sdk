# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["EnterpriseManagedAuthSSOConfigParam"]


class EnterpriseManagedAuthSSOConfigParam(TypedDict, total=False):
    """Binds an idp issuer to one of the organization's active enterprise connections.

    The protocol and issuer are read from the connection.
    """

    sso_connection_id: Required[str]
    """
    ID of one of the organization's active enterprise single sign-on connections, as
    listed by the connections endpoint.
    """

    saml_name_qualifier: str

    saml_nameid_format: str
    """Required for a SAML connection. Transient NameID formats are not accepted."""

    saml_sp_name_qualifier: str
