# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["AuditLogEntry", "Change", "ChangeNew", "ChangeOld"]


class ChangeNew(BaseModel):
    """Values of the resource fields that changed.

    Only fields that were set appear. Absent on the old side of a create and the new side of a delete.
    """

    bucket: Optional[str] = None

    kms_key_id: Optional[str] = None

    prefix: Optional[str] = None

    project_ids: Optional[List[str]] = None

    region: Optional[str] = None

    role_arn: Optional[str] = None

    scope: Optional[str] = None

    status: Optional[str] = None


class ChangeOld(BaseModel):
    """Values of the resource fields that changed.

    Only fields that were set appear. Absent on the old side of a create and the new side of a delete.
    """

    bucket: Optional[str] = None

    kms_key_id: Optional[str] = None

    prefix: Optional[str] = None

    project_ids: Optional[List[str]] = None

    region: Optional[str] = None

    role_arn: Optional[str] = None

    scope: Optional[str] = None

    status: Optional[str] = None


class Change(BaseModel):
    """A committed change to a resource.

    A change made by Kernel support is its own record, with `auth_strategy` set to `kernel_staff`, `email` set to the display name `Kernel support`, and empty HTTP fields (method, path, route, domain, client_ip, user_agent). A change made through the API instead appears on the record of that request.
    """

    action: Literal["create", "update", "delete"]

    resource_id: str
    """ID of the changed resource."""

    resource_type: str
    """Type of the changed resource."""

    new: Optional[ChangeNew] = None
    """Values of the resource fields that changed.

    Only fields that were set appear. Absent on the old side of a create and the new
    side of a delete.
    """

    old: Optional[ChangeOld] = None
    """Values of the resource fields that changed.

    Only fields that were set appear. Absent on the old side of a create and the new
    side of a delete.
    """


class AuditLogEntry(BaseModel):
    auth_strategy: str
    """Authentication strategy used for the request."""

    client_ip: str
    """Client IP address."""

    domain: str
    """Request host."""

    duration_ms: int
    """Request duration in milliseconds."""

    email: str
    """Email of the authenticated user at request time, if any."""

    method: str
    """HTTP method."""

    path: str
    """Request path."""

    route: str
    """Matched API route pattern, if available."""

    status: int
    """HTTP response status code."""

    timestamp: datetime
    """UTC time when the request was received."""

    user_agent: str
    """User agent header."""

    user_id: str
    """ID of the authenticated user, if any."""

    change: Optional[Change] = None
    """A committed change to a resource.

    A change made by Kernel support is its own record, with `auth_strategy` set to
    `kernel_staff`, `email` set to the display name `Kernel support`, and empty HTTP
    fields (method, path, route, domain, client_ip, user_agent). A change made
    through the API instead appears on the record of that request.
    """
