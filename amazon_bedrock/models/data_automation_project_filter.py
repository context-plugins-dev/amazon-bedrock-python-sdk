from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.project_stage import ProjectStageOrStr


class DataAutomationProjectFilter(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    project_stage: Optional[ProjectStageOrStr] = Field(default=UNSET, alias="projectStage")


class DataAutomationProjectFilterDict(TypedDict):
    project_arn: str
    project_stage: NotRequired[ProjectStageOrStr]
