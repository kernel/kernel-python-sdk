# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .enterprise_managed_auth_permission_option import EnterpriseManagedAuthPermissionOption

__all__ = ["EnterpriseManagedAuthPermissionGroup"]


class EnterpriseManagedAuthPermissionGroup(BaseModel):
    hint: str

    key: str

    options: List[EnterpriseManagedAuthPermissionOption]

    organization: bool
    """Whether the group applies to the whole organization.

    Such groups can be selected only for all_projects.
    """

    title: str
