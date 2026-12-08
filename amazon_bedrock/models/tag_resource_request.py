from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_data_automation_runtime_tag import BedrockDataAutomationRuntimeTag, BedrockDataAutomationRuntimeTagDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceARN")
    tags: list[BedrockDataAutomationRuntimeTag]


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[BedrockDataAutomationRuntimeTagDict]
