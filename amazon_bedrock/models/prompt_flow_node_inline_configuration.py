from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.template_type import TemplateTypeOrStr
from .prompt_inference_configuration import PromptInferenceConfiguration, PromptInferenceConfigurationDict
from .prompt_template_configuration import PromptTemplateConfiguration, PromptTemplateConfigurationDict


class PromptFlowNodeInlineConfiguration(SdkBaseModel):
    template_type: TemplateTypeOrStr = Field(alias="templateType")
    """The type of prompt template."""

    template_configuration: PromptTemplateConfiguration = Field(alias="templateConfiguration")
    """Exactly one member is set."""

    model_id: str = Field(alias="modelId")
    """The unique identifier of the model or inference profile to run inference with."""

    inference_configuration: Optional[PromptInferenceConfiguration] = Field(
        default=UNSET, alias="inferenceConfiguration"
    )
    """Exactly one member is set."""

    additional_model_request_fields: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """Additional fields to be included in the model request for the Prompt node."""


class PromptFlowNodeInlineConfigurationDict(TypedDict):
    template_type: TemplateTypeOrStr
    template_configuration: PromptTemplateConfigurationDict
    model_id: str
    inference_configuration: NotRequired[PromptInferenceConfigurationDict]
    additional_model_request_fields: NotRequired[dict[str, Any]]
