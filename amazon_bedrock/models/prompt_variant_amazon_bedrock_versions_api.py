from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.template_type_prompt_variant import TemplateTypePromptVariantOrStr
from .prompt_gen_ai_resource import PromptGenAiResource, PromptGenAiResourceDict
from .prompt_inference_configuration import PromptInferenceConfiguration, PromptInferenceConfigurationDict
from .prompt_metadata_entry import PromptMetadataEntry, PromptMetadataEntryDict
from .prompt_template_configuration import PromptTemplateConfiguration, PromptTemplateConfigurationDict


class PromptVariantAmazonBedrockVersionsApi(SdkBaseModel):
    name: str
    """The name of the prompt variant."""

    template_type: TemplateTypePromptVariantOrStr = Field(alias="templateType")
    """The type of prompt template to use."""

    template_configuration: PromptTemplateConfiguration = Field(alias="templateConfiguration")
    """Exactly one member is set."""

    model_id: Optional[str] = Field(default=UNSET, alias="modelId")
    """The unique identifier of the model or inference profile with which to run inference on the prompt."""

    inference_configuration: Optional[PromptInferenceConfiguration] = Field(
        default=UNSET, alias="inferenceConfiguration"
    )
    """Exactly one member is set."""

    metadata: Optional[list[PromptMetadataEntry]] = UNSET
    """An array of objects, each containing a key-value pair that defines a metadata tag and value to attach to a prompt
    variant."""

    additional_model_request_fields: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """Contains model-specific inference configurations that aren't in the inferenceConfiguration field. To see
    model-specific inference parameters, see Inference request parameters and response fields for foundation models."""

    gen_ai_resource: Optional[PromptGenAiResource] = Field(default=UNSET, alias="genAiResource")
    """Exactly one member is set."""


class PromptVariantAmazonBedrockVersionsApiDict(TypedDict):
    name: str
    template_type: TemplateTypePromptVariantOrStr
    template_configuration: PromptTemplateConfigurationDict
    model_id: NotRequired[str]
    inference_configuration: NotRequired[PromptInferenceConfigurationDict]
    metadata: NotRequired[list[PromptMetadataEntryDict]]
    additional_model_request_fields: NotRequired[dict[str, Any]]
    gen_ai_resource: NotRequired[PromptGenAiResourceDict]
