from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .actor_summary import ActorSummary, ActorSummaryDict


class ListActorsOutput(SdkBaseModel):
    actor_summaries: list[ActorSummary] = Field(alias="actorSummaries")
    """The list of actor summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use in a subsequent request to get the next set of results. This value is null when there are no
    more results to return."""


class ListActorsOutputDict(TypedDict):
    actor_summaries: list[ActorSummaryDict]
    next_token: NotRequired[str]
