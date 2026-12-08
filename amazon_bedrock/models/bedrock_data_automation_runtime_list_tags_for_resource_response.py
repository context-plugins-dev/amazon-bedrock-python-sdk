from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_data_automation_runtime_tag import BedrockDataAutomationRuntimeTag, BedrockDataAutomationRuntimeTagDict


class BedrockDataAutomationRuntimeListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[list[BedrockDataAutomationRuntimeTag]] = UNSET


class BedrockDataAutomationRuntimeListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[list[BedrockDataAutomationRuntimeTagDict]]
