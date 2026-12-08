from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_automation_library_summary import DataAutomationLibrarySummary, DataAutomationLibrarySummaryDict


class ListDataAutomationLibrariesResponse(SdkBaseModel):
    libraries: Optional[list[DataAutomationLibrarySummary]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListDataAutomationLibrariesResponseDict(TypedDict):
    libraries: NotRequired[list[DataAutomationLibrarySummaryDict]]
    next_token: NotRequired[str]
