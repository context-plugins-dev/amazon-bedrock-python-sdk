from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .blueprint_filter import BlueprintFilter, BlueprintFilterDict
from .data_automation_library_filter import DataAutomationLibraryFilter, DataAutomationLibraryFilterDict
from .enums.project_stage_filter import ProjectStageFilterOrStr
from .enums.resource_owner import ResourceOwnerOrStr


class DataAutomationProjectsRequestListDataAutomationProjects(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    project_stage_filter: Optional[ProjectStageFilterOrStr] = Field(default=UNSET, alias="projectStageFilter")
    blueprint_filter: Optional[BlueprintFilter] = Field(default=UNSET, alias="blueprintFilter")
    resource_owner: Optional[ResourceOwnerOrStr] = Field(default=UNSET, alias="resourceOwner")
    library_filter: Optional[DataAutomationLibraryFilter] = Field(default=UNSET, alias="libraryFilter")


class DataAutomationProjectsRequestListDataAutomationProjectsDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    project_stage_filter: NotRequired[ProjectStageFilterOrStr]
    blueprint_filter: NotRequired[BlueprintFilterDict]
    resource_owner: NotRequired[ResourceOwnerOrStr]
    library_filter: NotRequired[DataAutomationLibraryFilterDict]
