# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal, TypedDict

__all__ = ["BrowserListParams"]


class BrowserListParams(TypedDict, total=False):
    include_deleted: bool
    """Deprecated: Use status=all instead.

    When true, includes soft-deleted browser sessions in the results alongside
    active sessions.
    """

    limit: int
    """Maximum number of results to return. Defaults to 20, maximum 100."""

    offset: int
    """Deprecated: Use page_token instead.

    Number of results to skip. Defaults to 0. Ignored when page_token is set.
    """

    page_token: str
    """Page token from X-Next-Page-Token for the next page of results."""

    query: str
    """Search browsers by name, session ID, profile name or ID, proxy ID, or pool name.

    With `status=deleted` or `status=all`, only browsers created in the last 24
    hours are searched, including active ones; use `status=active` to search all
    active browsers.
    """

    region: Literal["us-east", "us-west", "eu-west", "ap-southeast"]
    """Filter sessions by geographic region. Omit to list sessions in all regions."""

    status: Literal["active", "deleted", "all"]
    """Filter sessions by status.

    "active" returns only active sessions (default), "deleted" returns only
    soft-deleted sessions, "all" returns both.
    """

    tags: Dict[str, str]
    """Filter sessions by tag key-value pairs using deepObject style, e.g.

    ?tags[team]=backend&tags[env]=staging. Multiple pairs are ANDed: a session must
    match every supplied pair exactly. With `status=deleted` or `status=all`, only
    browsers created in the last 24 hours are matched; use `status=active` to match
    all active browsers.
    """
