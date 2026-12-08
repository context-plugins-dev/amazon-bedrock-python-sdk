from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_evaluator_summary import (
    BedrockAgentcoreControlEvaluatorSummary,
    BedrockAgentcoreControlEvaluatorSummaryDict,
)


class ListEvaluatorsResponse(SdkBaseModel):
    evaluators: list[BedrockAgentcoreControlEvaluatorSummary]
    """The list of evaluator summaries containing basic information about each evaluator."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use in a subsequent request to retrieve the next page of results."""


class ListEvaluatorsResponseDict(TypedDict):
    evaluators: list[BedrockAgentcoreControlEvaluatorSummaryDict]
    next_token: NotRequired[str]
