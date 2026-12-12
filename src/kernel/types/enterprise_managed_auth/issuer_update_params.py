# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from ..._types import SequenceNotStr
from .enterprise_managed_auth_sso_config_param import EnterpriseManagedAuthSSOConfigParam
from .enterprise_managed_auth_project_scope_mode import EnterpriseManagedAuthProjectScopeMode

__all__ = ["IssuerUpdateParams"]


class IssuerUpdateParams(TypedDict, total=False):
    expected_version: Required[int]
    """The security_version the caller read.

    The update is refused if the issuer changed since.
    """

    admin_policy_options: Optional[SequenceNotStr[str]]
    """Omit to leave unchanged; pass null to clear the administrator override."""

    allowed_client_ids: SequenceNotStr[str]

    enabled: bool

    jit_project_auto_create: bool
    """
    Omit to leave unchanged; set to false when switching project_scope_mode away
    from per_user_project.
    """

    member_policy_options: SequenceNotStr[str]

    name: str

    project_scope_mode: EnterpriseManagedAuthProjectScopeMode
    """Which project an issuer's access tokens are bound to.

    selected_project: one chosen project. all_projects: every project of the
    organization, including future ones. per_user_project: each member's own
    personal project.
    """

    selected_project_id: Optional[str]
    """Omit to leave unchanged; pass null when switching away from selected_project."""

    sso: Optional[EnterpriseManagedAuthSSOConfigParam]
    """Binds an idp issuer to one of the organization's active enterprise connections.

    The protocol and issuer are read from the connection.
    """
