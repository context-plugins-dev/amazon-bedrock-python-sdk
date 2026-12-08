from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_data_automation_runtime_output_configuration import (
    BedrockDataAutomationRuntimeOutputConfiguration,
    BedrockDataAutomationRuntimeOutputConfigurationDict,
)
from .enums.semantic_modality import SemanticModalityOrStr
from .output_segment import OutputSegment, OutputSegmentDict


class InvokeDataAutomationResponse(SdkBaseModel):
    output_configuration: Optional[BedrockDataAutomationRuntimeOutputConfiguration] = Field(
        default=UNSET, alias="outputConfiguration"
    )
    semantic_modality: SemanticModalityOrStr = Field(alias="semanticModality")
    """Detected semantic modality"""

    output_segments: Optional[list[OutputSegment]] = Field(default=UNSET, alias="outputSegments")
    """List of outputs for each logical sub-doc"""


class InvokeDataAutomationResponseDict(TypedDict):
    output_configuration: NotRequired[BedrockDataAutomationRuntimeOutputConfigurationDict]
    semantic_modality: SemanticModalityOrStr
    output_segments: NotRequired[list[OutputSegmentDict]]
