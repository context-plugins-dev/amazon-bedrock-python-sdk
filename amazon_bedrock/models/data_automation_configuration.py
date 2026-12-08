from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stage_data_automation_configuration import StageDataAutomationConfigurationOrStr


class DataAutomationConfiguration(SdkBaseModel):
    data_automation_project_arn: str = Field(alias="dataAutomationProjectArn")
    """Data automation project arn."""

    stage: Optional[StageDataAutomationConfigurationOrStr] = UNSET
    """Data automation stage."""


class DataAutomationConfigurationDict(TypedDict):
    data_automation_project_arn: str
    stage: NotRequired[StageDataAutomationConfigurationOrStr]
