# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["ReportQueryParams", "Aggregate", "TaskFilter"]


class ReportQueryParams(TypedDict, total=False):
    aggregate: Required[Aggregate]
    """The value computed for each group."""

    group_by: Required[SequenceNotStr[str]]
    """Fields of the report data to group by, such as data.symptom.

    Enums, numbers, booleans and strings of at most 255 characters can be grouped
    by. A report without a field groups under null.
    """

    occurred_after: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """Include reports that occurred at or after this time."""

    occurred_before: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """Include reports that occurred before this time.

    At most 30 days after occurred_after.
    """

    type: Required[str]
    """Report type to query."""

    filters: Dict[str, Union[str, float, bool]]
    """
    Exact matches on fields of the report data, keyed by field, such as
    {"data.site":"booking.com"}. Reports without the field do not match.
    """

    limit: int
    """Maximum number of groups to return, largest value first."""

    schema_version: int
    """Schema version to query.

    Fields are checked against this version's schema and only reports submitted with
    it are included. Defaults to the type's latest version.
    """

    task_filter: TaskFilter
    """Only include reports whose task matches every filter given."""


class Aggregate(TypedDict, total=False):
    """The value computed for each group."""

    operation: Required[Literal["count", "count_distinct", "sum", "avg"]]
    """
    count counts reports; count_distinct counts distinct task_id values; sum and avg
    aggregate a numeric field of the report data, leaving out reports without it.
    """

    field: str
    """Optional for count, where it can only be id.

    task_id for count_distinct, or a numeric data field such as
    data.expected_amount.minor_units for sum and avg.
    """


class TaskFilter(TypedDict, total=False):
    """Only include reports whose task matches every filter given."""

    browser_ids: SequenceNotStr[str]
    """Only tasks linked to at least one of these browsers."""

    metadata: Dict[str, str]
    """Task metadata entries the task must have, with these exact values."""

    started_after: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Only tasks that started at or after this time."""

    started_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Only tasks that started before this time."""
