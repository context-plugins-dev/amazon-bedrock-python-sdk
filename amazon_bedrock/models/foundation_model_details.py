from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.customizations_supported import CustomizationsSupportedOrStr
from .enums.inference_types_supported import InferenceTypesSupportedOrStr
from .enums.input_modality import InputModalityOrStr
from .enums.output_modality import OutputModalityOrStr
from .foundation_model_lifecycle import FoundationModelLifecycle, FoundationModelLifecycleDict


class FoundationModelDetails(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The model Amazon Resource Name (ARN)."""

    model_id: str = Field(alias="modelId")
    """The model identifier."""

    model_name: Optional[str] = Field(default=UNSET, alias="modelName")
    """The model name."""

    provider_name: Optional[str] = Field(default=UNSET, alias="providerName")
    """The model's provider name."""

    input_modalities: Optional[list[InputModalityOrStr]] = Field(default=UNSET, alias="inputModalities")
    """The input modalities that the model supports."""

    output_modalities: Optional[list[OutputModalityOrStr]] = Field(default=UNSET, alias="outputModalities")
    """The output modalities that the model supports."""

    response_streaming_supported: Optional[bool] = Field(default=UNSET, alias="responseStreamingSupported")
    """Indicates whether the model supports streaming."""

    customizations_supported: Optional[list[CustomizationsSupportedOrStr]] = Field(
        default=UNSET, alias="customizationsSupported"
    )
    """The customization that the model supports."""

    inference_types_supported: Optional[list[InferenceTypesSupportedOrStr]] = Field(
        default=UNSET, alias="inferenceTypesSupported"
    )
    """The inference types that the model supports."""

    model_lifecycle: Optional[FoundationModelLifecycle] = Field(default=UNSET, alias="modelLifecycle")


class FoundationModelDetailsDict(TypedDict):
    model_arn: str
    model_id: str
    model_name: NotRequired[str]
    provider_name: NotRequired[str]
    input_modalities: NotRequired[list[InputModalityOrStr]]
    output_modalities: NotRequired[list[OutputModalityOrStr]]
    response_streaming_supported: NotRequired[bool]
    customizations_supported: NotRequired[list[CustomizationsSupportedOrStr]]
    inference_types_supported: NotRequired[list[InferenceTypesSupportedOrStr]]
    model_lifecycle: NotRequired[FoundationModelLifecycleDict]
