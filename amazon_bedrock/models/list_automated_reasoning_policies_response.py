from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_summary import AutomatedReasoningPolicySummary, AutomatedReasoningPolicySummaryDict


class ListAutomatedReasoningPoliciesResponse(SdkBaseModel):
    automated_reasoning_policy_summaries: list[AutomatedReasoningPolicySummary] = Field(
        alias="automatedReasoningPolicySummaries"
    )
    """A list of Automated Reasoning policy summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use in a subsequent request to retrieve the next page of results."""


class ListAutomatedReasoningPoliciesResponseDict(TypedDict):
    automated_reasoning_policy_summaries: list[AutomatedReasoningPolicySummaryDict]
    next_token: NotRequired[str]
