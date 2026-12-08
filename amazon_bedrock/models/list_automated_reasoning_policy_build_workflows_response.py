from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_build_workflow_summary import (
    AutomatedReasoningPolicyBuildWorkflowSummary,
    AutomatedReasoningPolicyBuildWorkflowSummaryDict,
)


class ListAutomatedReasoningPolicyBuildWorkflowsResponse(SdkBaseModel):
    automated_reasoning_policy_build_workflow_summaries: list[AutomatedReasoningPolicyBuildWorkflowSummary] = Field(
        alias="automatedReasoningPolicyBuildWorkflowSummaries"
    )
    """A list of build workflow summaries, each containing key information about a build workflow including its status
    and timestamps."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token to use in subsequent requests to retrieve additional build workflows."""


class ListAutomatedReasoningPolicyBuildWorkflowsResponseDict(TypedDict):
    automated_reasoning_policy_build_workflow_summaries: list[AutomatedReasoningPolicyBuildWorkflowSummaryDict]
    next_token: NotRequired[str]
