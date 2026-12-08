from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt_summary import PromptSummary, PromptSummaryDict


class ListPromptsResponse(SdkBaseModel):
    prompt_summaries: list[PromptSummary] = Field(alias="promptSummaries")
    """A list, each member of which contains information about a prompt using Prompt management."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListPromptsResponseDict(TypedDict):
    prompt_summaries: list[PromptSummaryDict]
    next_token: NotRequired[str]
