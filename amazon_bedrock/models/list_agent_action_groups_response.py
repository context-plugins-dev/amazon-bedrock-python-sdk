from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_group_summary import ActionGroupSummary, ActionGroupSummaryDict


class ListAgentActionGroupsResponse(SdkBaseModel):
    action_group_summaries: list[ActionGroupSummary] = Field(alias="actionGroupSummaries")
    """A list of objects, each of which contains information about an action group."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListAgentActionGroupsResponseDict(TypedDict):
    action_group_summaries: list[ActionGroupSummaryDict]
    next_token: NotRequired[str]
