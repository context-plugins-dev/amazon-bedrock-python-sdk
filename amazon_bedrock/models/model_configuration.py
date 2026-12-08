from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inference_configuration import InferenceConfiguration, InferenceConfigurationDict


class ModelConfiguration(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The model to use for optimization. The value depends on the resource that you use: If you use a base model,
    specify the model ID or its ARN. For a list of model IDs, see Models at a glance in the Amazon Bedrock User Guide.
    If you use a cross-Region (system-defined) inference profile, specify the inference profile ID or its ARN. For a
    list of inference profile IDs, see Supported Regions and models for inference profiles in the Amazon Bedrock User
    Guide. If you use an application inference profile, specify its full ARN, including the account ID and Region."""

    inference_config: Optional[InferenceConfiguration] = Field(default=UNSET, alias="inferenceConfig")
    additional_model_request_fields: Optional[dict[str, dict[str, Any]]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """Additional model request fields. Use this to pass model-specific parameters that are not included in the standard
    inference configuration."""


class ModelConfigurationDict(TypedDict):
    model_id: str
    inference_config: NotRequired[InferenceConfigurationDict]
    additional_model_request_fields: NotRequired[dict[str, dict[str, Any]]]
