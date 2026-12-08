from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_automation_library_entity_summary import (
    DataAutomationLibraryEntitySummary,
    DataAutomationLibraryEntitySummaryDict,
)


class ListDataAutomationLibraryEntitiesResponse(SdkBaseModel):
    entities: Optional[list[DataAutomationLibraryEntitySummary]] = UNSET
    """List of entities"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token for retrieving the next set of results"""


class ListDataAutomationLibraryEntitiesResponseDict(TypedDict):
    entities: NotRequired[list[DataAutomationLibraryEntitySummaryDict]]
    next_token: NotRequired[str]
