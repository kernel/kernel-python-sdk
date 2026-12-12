# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import TypeAlias

from .enterprise_managed_auth_connection import EnterpriseManagedAuthConnection

__all__ = ["ConnectionListResponse"]

ConnectionListResponse: TypeAlias = List[EnterpriseManagedAuthConnection]
