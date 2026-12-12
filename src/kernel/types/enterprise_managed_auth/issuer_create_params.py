# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ..._types import SequenceNotStr
from .enterprise_managed_auth_issuer_kind import EnterpriseManagedAuthIssuerKind
from .enterprise_managed_auth_sso_config_param import EnterpriseManagedAuthSSOConfigParam
from .enterprise_managed_auth_project_scope_mode import EnterpriseManagedAuthProjectScopeMode

__all__ = ["IssuerCreateParams"]


class IssuerCreateParams(TypedDict, total=False):
    issuer_kind: Required[EnterpriseManagedAuthIssuerKind]
    """Who signs the issuer's assertions.

    claude: a Claude organization, at
    https://identity.anthropic.com/issuers/<issuer-id>, a host reserved for this
    kind; members are matched by verified email. idp: any other identity provider.
    With sso set, members are matched by the single sign-on subject of the bound
    enterprise connection and never by email. Without sso, members are matched by
    verified email and only confidential clients listed in allowed_client_ids may
    present its assertions.
    """

    issuer_url: Required[str]

    name: Required[str]

    project_scope_mode: Required[EnterpriseManagedAuthProjectScopeMode]
    """Which project an issuer's access tokens are bound to.

    selected_project: one chosen project. all_projects: every project of the
    organization, including future ones. per_user_project: each member's own
    personal project.
    """

    admin_policy_options: SequenceNotStr[str]

    allowed_client_ids: SequenceNotStr[str]
    """Required for idp issuers, which must list every client.

    An idp issuer with sso lists Claude's client ID when it serves Claude; one
    without sso may list confidential clients only.
    """

    enabled: bool

    jit_project_auto_create: bool

    member_policy_options: SequenceNotStr[str]
    """Defaults to the permissions that view and use project resources."""

    selected_project_id: str
    """Required for selected_project."""

    sso: EnterpriseManagedAuthSSOConfigParam
    """Binds an idp issuer to one of the organization's active enterprise connections.

    The protocol and issuer are read from the connection.
    """
