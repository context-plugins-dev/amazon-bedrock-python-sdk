from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .blueprint_summary import BlueprintSummary, BlueprintSummaryDict


class ListBlueprintsResponse(SdkBaseModel):
    blueprints: list[BlueprintSummary]
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListBlueprintsResponseDict(TypedDict):
    blueprints: list[BlueprintSummaryDict]
    next_token: NotRequired[str]
