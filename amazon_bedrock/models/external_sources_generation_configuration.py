from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_configuration import GuardrailConfiguration, GuardrailConfigurationDict
from .kb_inference_config import KbInferenceConfig, KbInferenceConfigDict
from .prompt_template import PromptTemplate, PromptTemplateDict


class ExternalSourcesGenerationConfiguration(SdkBaseModel):
    prompt_template: Optional[PromptTemplate] = Field(default=UNSET, alias="promptTemplate")
    guardrail_configuration: Optional[GuardrailConfiguration] = Field(default=UNSET, alias="guardrailConfiguration")
    kb_inference_config: Optional[KbInferenceConfig] = Field(default=UNSET, alias="kbInferenceConfig")
    additional_model_request_fields: Optional[dict[str, dict[str, Any]]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """Additional model parameters and their corresponding values not included in the text inference configuration for
    an external source. Takes in custom model parameters specific to the language model being used."""


class ExternalSourcesGenerationConfigurationDict(TypedDict):
    prompt_template: NotRequired[PromptTemplateDict]
    guardrail_configuration: NotRequired[GuardrailConfigurationDict]
    kb_inference_config: NotRequired[KbInferenceConfigDict]
    additional_model_request_fields: NotRequired[dict[str, dict[str, Any]]]
