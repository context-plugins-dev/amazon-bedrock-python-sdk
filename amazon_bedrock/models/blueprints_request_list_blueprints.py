from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_automation_project_filter import DataAutomationProjectFilter, DataAutomationProjectFilterDict
from .enums.blueprint_stage_filter import BlueprintStageFilterOrStr
from .enums.resource_owner import ResourceOwnerOrStr


class BlueprintsRequestListBlueprints(SdkBaseModel):
    blueprint_arn: Optional[str] = Field(default=UNSET, alias="blueprintArn")
    resource_owner: Optional[ResourceOwnerOrStr] = Field(default=UNSET, alias="resourceOwner")
    blueprint_stage_filter: Optional[BlueprintStageFilterOrStr] = Field(default=UNSET, alias="blueprintStageFilter")
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    project_filter: Optional[DataAutomationProjectFilter] = Field(default=UNSET, alias="projectFilter")


class BlueprintsRequestListBlueprintsDict(TypedDict):
    blueprint_arn: NotRequired[str]
    resource_owner: NotRequired[ResourceOwnerOrStr]
    blueprint_stage_filter: NotRequired[BlueprintStageFilterOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    project_filter: NotRequired[DataAutomationProjectFilterDict]
