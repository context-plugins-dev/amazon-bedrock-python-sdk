from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .branch_filter import BranchFilter, BranchFilterDict
from .event_metadata_filter_expression import EventMetadataFilterExpression, EventMetadataFilterExpressionDict


class FilterInput(SdkBaseModel):
    branch: Optional[BranchFilter] = UNSET
    event_metadata: Optional[list[EventMetadataFilterExpression]] = Field(default=UNSET, alias="eventMetadata")
    """Event metadata filter criteria to apply when retrieving events."""


class FilterInputDict(TypedDict):
    branch: NotRequired[BranchFilterDict]
    event_metadata: NotRequired[list[EventMetadataFilterExpressionDict]]
