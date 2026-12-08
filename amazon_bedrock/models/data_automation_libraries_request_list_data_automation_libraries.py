from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_automation_project_filter import DataAutomationProjectFilter, DataAutomationProjectFilterDict


class DataAutomationLibrariesRequestListDataAutomationLibraries(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    project_filter: Optional[DataAutomationProjectFilter] = Field(default=UNSET, alias="projectFilter")


class DataAutomationLibrariesRequestListDataAutomationLibrariesDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    project_filter: NotRequired[DataAutomationProjectFilterDict]
