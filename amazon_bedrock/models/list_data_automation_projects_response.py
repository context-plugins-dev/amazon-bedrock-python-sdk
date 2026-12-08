from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_automation_project_summary import DataAutomationProjectSummary, DataAutomationProjectSummaryDict


class ListDataAutomationProjectsResponse(SdkBaseModel):
    projects: list[DataAutomationProjectSummary]
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListDataAutomationProjectsResponseDict(TypedDict):
    projects: list[DataAutomationProjectSummaryDict]
    next_token: NotRequired[str]
