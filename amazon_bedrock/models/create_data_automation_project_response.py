from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.project_stage import ProjectStageOrStr
from .enums.status_amazon_bedrock_data_automation_projects_api import StatusAmazonBedrockDataAutomationProjectsApiOrStr


class CreateDataAutomationProjectResponse(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    project_stage: Optional[ProjectStageOrStr] = Field(default=UNSET, alias="projectStage")
    status: Optional[StatusAmazonBedrockDataAutomationProjectsApiOrStr] = UNSET


class CreateDataAutomationProjectResponseDict(TypedDict):
    project_arn: str
    project_stage: NotRequired[ProjectStageOrStr]
    status: NotRequired[StatusAmazonBedrockDataAutomationProjectsApiOrStr]
