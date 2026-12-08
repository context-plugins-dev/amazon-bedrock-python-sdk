from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_summary import PolicySummary, PolicySummaryDict


class ListPolicySummariesResponse(SdkBaseModel):
    policies: list[PolicySummary]
    """An array of policy summary objects that match the specified criteria. Each summary contains resource identifiers,
    status, and timestamps without customer-encrypted content."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that can be used in subsequent ListPolicySummaries calls to retrieve additional results. This
    token is only present when there are more results available."""


class ListPolicySummariesResponseDict(TypedDict):
    policies: list[PolicySummaryDict]
    next_token: NotRequired[str]
