# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from ..._models import BaseModel
from .enterprise_managed_auth_sso import EnterpriseManagedAuthSSO
from .enterprise_managed_auth_issuer_kind import EnterpriseManagedAuthIssuerKind
from .enterprise_managed_auth_issuer_problem import EnterpriseManagedAuthIssuerProblem
from .enterprise_managed_auth_project_scope_mode import EnterpriseManagedAuthProjectScopeMode

__all__ = ["EnterpriseManagedAuthIssuer"]


class EnterpriseManagedAuthIssuer(BaseModel):
    id: str

    admin_policy_options: Optional[List[str]] = None
    """
    Permission option keys granted to organization administrators, or null when
    administrators receive the member policy.
    """

    allowed_client_ids: List[str]
    """Client IDs that may present this issuer's assertions.

    Empty is valid only for a claude issuer and allows Claude's public client alone.
    """

    created_at: datetime

    created_by_user_id: Optional[str] = None

    enabled: bool

    issuer_kind: EnterpriseManagedAuthIssuerKind
    """Who signs the issuer's assertions.

    claude: a Claude organization, at
    https://identity.anthropic.com/issuers/<issuer-id>, a host reserved for this
    kind; members are matched by verified email. idp: any other identity provider.
    With sso set, members are matched by the single sign-on subject of the bound
    enterprise connection and never by email. Without sso, members are matched by
    verified email and only confidential clients listed in allowed_client_ids may
    present its assertions.
    """

    issuer_url: str
    """The exact iss of the issuer's assertions.

    An issuer URL is trusted by at most one organization.
    """

    jit_project_auto_create: bool
    """Whether a member's personal project is created on first use.

    Applies to per_user_project.
    """

    member_policy_options: List[str]
    """Permission option keys granted to members."""

    name: str

    org_id: str

    problem: Optional[EnterpriseManagedAuthIssuerProblem] = None
    """Why a trusted issuer cannot currently exchange assertions.

    connection_inactive: the bound enterprise single sign-on connection is no longer
    active. project_inactive: the selected project is no longer active.
    """

    project_scope_mode: EnterpriseManagedAuthProjectScopeMode
    """Which project an issuer's access tokens are bound to.

    selected_project: one chosen project. all_projects: every project of the
    organization, including future ones. per_user_project: each member's own
    personal project.
    """

    security_version: int
    """Authority revision.

    It changes on every edit that changes what the issuer's assertions may do.
    """

    selected_project_id: Optional[str] = None

    updated_at: datetime

    sso: Optional[EnterpriseManagedAuthSSO] = None
    """
    The enterprise connection an idp issuer's members sign in through and the
    subject namespace of that connection.
    """

    sso_index_started: Optional[bool] = None
    """
    Present on creating an SSO-bound idp issuer, or on a non-disable update when sso
    is supplied or the resolved enterprise connection changed. False means the
    issuer was saved but indexing its single sign-on users could not be started;
    save the issuer with sso again to retry.
    """
