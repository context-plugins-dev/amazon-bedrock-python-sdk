from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_automation_project import DataAutomationProject, DataAutomationProjectDict


class GetDataAutomationProjectResponse(SdkBaseModel):
    project: DataAutomationProject


class GetDataAutomationProjectResponseDict(TypedDict):
    project: DataAutomationProjectDict
