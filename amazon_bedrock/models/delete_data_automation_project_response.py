from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_bedrock_data_automation_projects_api import StatusAmazonBedrockDataAutomationProjectsApiOrStr


class DeleteDataAutomationProjectResponse(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    status: Optional[StatusAmazonBedrockDataAutomationProjectsApiOrStr] = UNSET


class DeleteDataAutomationProjectResponseDict(TypedDict):
    project_arn: str
    status: NotRequired[StatusAmazonBedrockDataAutomationProjectsApiOrStr]
