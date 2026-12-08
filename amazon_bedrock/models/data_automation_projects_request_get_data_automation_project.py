from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.project_stage_data_automation_projects_request import ProjectStageDataAutomationProjectsRequestOrStr


class DataAutomationProjectsRequestGetDataAutomationProject(SdkBaseModel):
    project_stage: Optional[ProjectStageDataAutomationProjectsRequestOrStr] = Field(default=UNSET, alias="projectStage")
    """Optional field to delete a specific DataAutomationProject stage"""


class DataAutomationProjectsRequestGetDataAutomationProjectDict(TypedDict):
    project_stage: NotRequired[ProjectStageDataAutomationProjectsRequestOrStr]
