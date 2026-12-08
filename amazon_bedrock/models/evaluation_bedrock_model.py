from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .performance_configuration import PerformanceConfiguration, PerformanceConfigurationDict


class EvaluationBedrockModel(SdkBaseModel):
    model_identifier: str = Field(alias="modelIdentifier")
    """The ARN of the Amazon Bedrock model or inference profile specified."""

    inference_params: Optional[str] = Field(default=UNSET, alias="inferenceParams")
    """Each Amazon Bedrock support different inference parameters that change how the model behaves during inference."""

    performance_config: Optional[PerformanceConfiguration] = Field(default=UNSET, alias="performanceConfig")


class EvaluationBedrockModelDict(TypedDict):
    model_identifier: str
    inference_params: NotRequired[str]
    performance_config: NotRequired[PerformanceConfigurationDict]
