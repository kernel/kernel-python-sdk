# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .enterprise_managed_auth_permission_group import EnterpriseManagedAuthPermissionGroup

__all__ = ["EnterpriseManagedAuthPermissionCatalog"]


class EnterpriseManagedAuthPermissionCatalog(BaseModel):
    groups: List[EnterpriseManagedAuthPermissionGroup]
