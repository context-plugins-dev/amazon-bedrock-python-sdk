from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.input_action_guardrail_content_filter_config import InputActionGuardrailContentFilterConfigOrStr
from .enums.input_modality_amazon_bedrock_guardrails_api import InputModalityAmazonBedrockGuardrailsApiOrStr
from .enums.input_strength import InputStrengthOrStr
from .enums.output_action_variant_xgedal import OutputActionVariantXgedalOrStr
from .enums.output_modality_amazon_bedrock_guardrails_api import OutputModalityAmazonBedrockGuardrailsApiOrStr
from .enums.output_strength import OutputStrengthOrStr
from .enums.type_sexual import TypeSexualOrStr


class GuardrailContentFilterConfig(SdkBaseModel):
    type_: TypeSexualOrStr = Field(alias="type")
    """The harmful category that the content filter is applied to."""

    input_strength: InputStrengthOrStr = Field(alias="inputStrength")
    """The strength of the content filter to apply to prompts. As you increase the filter strength, the likelihood of
    filtering harmful content increases and the probability of seeing harmful content in your application reduces."""

    output_strength: OutputStrengthOrStr = Field(alias="outputStrength")
    """The strength of the content filter to apply to model responses. As you increase the filter strength, the
    likelihood of filtering harmful content increases and the probability of seeing harmful content in your application
    reduces."""

    input_modalities: Optional[list[InputModalityAmazonBedrockGuardrailsApiOrStr]] = Field(
        default=UNSET, alias="inputModalities"
    )
    """The input modalities selected for the guardrail content filter configuration."""

    output_modalities: Optional[list[OutputModalityAmazonBedrockGuardrailsApiOrStr]] = Field(
        default=UNSET, alias="outputModalities"
    )
    """The output modalities selected for the guardrail content filter configuration."""

    input_action: Optional[InputActionGuardrailContentFilterConfigOrStr] = Field(default=UNSET, alias="inputAction")
    """Specifies the action to take when harmful content is detected. Supported values include: BLOCK – Block the
    content and replace it with blocked messaging. NONE – Take no action but return detection information in the trace
    response."""

    output_action: Optional[OutputActionVariantXgedalOrStr] = Field(default=UNSET, alias="outputAction")
    """Specifies the action to take when harmful content is detected in the output. Supported values include: BLOCK –
    Block the content and replace it with blocked messaging. NONE – Take no action but return detection information in
    the trace response."""

    input_enabled: Optional[bool] = Field(default=UNSET, alias="inputEnabled")
    """Specifies whether to enable guardrail evaluation on the input. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""

    output_enabled: Optional[bool] = Field(default=UNSET, alias="outputEnabled")
    """Specifies whether to enable guardrail evaluation on the output. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""


class GuardrailContentFilterConfigDict(TypedDict):
    type_: TypeSexualOrStr
    input_strength: InputStrengthOrStr
    output_strength: OutputStrengthOrStr
    input_modalities: NotRequired[list[InputModalityAmazonBedrockGuardrailsApiOrStr]]
    output_modalities: NotRequired[list[OutputModalityAmazonBedrockGuardrailsApiOrStr]]
    input_action: NotRequired[InputActionGuardrailContentFilterConfigOrStr]
    output_action: NotRequired[OutputActionVariantXgedalOrStr]
    input_enabled: NotRequired[bool]
    output_enabled: NotRequired[bool]
