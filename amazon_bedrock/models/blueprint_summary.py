from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.blueprint_stage import BlueprintStageOrStr


class BlueprintSummary(SdkBaseModel):
    blueprint_arn: str = Field(alias="blueprintArn")
    blueprint_version: Optional[str] = Field(default=UNSET, alias="blueprintVersion")
    blueprint_stage: Optional[BlueprintStageOrStr] = Field(default=UNSET, alias="blueprintStage")
    blueprint_name: Optional[str] = Field(default=UNSET, alias="blueprintName")
    creation_time: RFC3339DateTime = Field(alias="creationTime")
    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")


class BlueprintSummaryDict(TypedDict):
    blueprint_arn: str
    blueprint_version: NotRequired[str]
    blueprint_stage: NotRequired[BlueprintStageOrStr]
    blueprint_name: NotRequired[str]
    creation_time: RFC3339DateTime
    last_modified_time: NotRequired[RFC3339DateTime]
