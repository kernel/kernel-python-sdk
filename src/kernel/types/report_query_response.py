# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List

from .._models import BaseModel

__all__ = ["ReportQueryResponse", "Group"]


class Group(BaseModel):
    key: Dict[str, object]
    """
    Value of each group_by field for this group, such as {"data.symptom":"captcha"};
    null when reports lack the field.
    """

    value: float
    """The aggregate for this group."""


class ReportQueryResponse(BaseModel):
    groups: List[Group]
