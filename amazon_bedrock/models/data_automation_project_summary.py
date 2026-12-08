from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.project_stage import ProjectStageOrStr
from .enums.project_type import ProjectTypeOrStr


class DataAutomationProjectSummary(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    project_stage: Optional[ProjectStageOrStr] = Field(default=UNSET, alias="projectStage")
    project_type: Optional[ProjectTypeOrStr] = Field(default=UNSET, alias="projectType")
    project_name: Optional[str] = Field(default=UNSET, alias="projectName")
    creation_time: RFC3339DateTime = Field(alias="creationTime")


class DataAutomationProjectSummaryDict(TypedDict):
    project_arn: str
    project_stage: NotRequired[ProjectStageOrStr]
    project_type: NotRequired[ProjectTypeOrStr]
    project_name: NotRequired[str]
    creation_time: RFC3339DateTime
