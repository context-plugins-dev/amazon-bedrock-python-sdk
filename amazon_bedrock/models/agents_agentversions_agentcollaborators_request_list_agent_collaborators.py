from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaborators(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of agent collaborators to return in one page of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""


class AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaboratorsDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
