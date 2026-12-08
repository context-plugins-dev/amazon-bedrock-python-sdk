from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_amazon_bedrock_guardrails_api import ActionAmazonBedrockGuardrailsApiOrStr
from .enums.input_action_guardrail_pii_entity import InputActionGuardrailPiiEntityOrStr
from .enums.output_action_guardrail_pii_entity import OutputActionGuardrailPiiEntityOrStr
from .enums.type_guardrail_pii_entity import TypeGuardrailPiiEntityOrStr


class GuardrailPiiEntity(SdkBaseModel):
    type_: TypeGuardrailPiiEntityOrStr = Field(alias="type")
    """The type of PII entity. For example, Social Security Number."""

    action: ActionAmazonBedrockGuardrailsApiOrStr
    """The configured guardrail action when PII entity is detected."""

    input_action: Optional[InputActionGuardrailPiiEntityOrStr] = Field(default=UNSET, alias="inputAction")
    """The action to take when harmful content is detected in the input. Supported values include: BLOCK – Block the
    content and replace it with blocked messaging. ANONYMIZE – Mask the content and replace it with identifier tags.
    NONE – Take no action but return detection information in the trace response."""

    output_action: Optional[OutputActionGuardrailPiiEntityOrStr] = Field(default=UNSET, alias="outputAction")
    """The action to take when harmful content is detected in the output. Supported values include: BLOCK – Block the
    content and replace it with blocked messaging. ANONYMIZE – Mask the content and replace it with identifier tags.
    NONE – Take no action but return detection information in the trace response."""

    input_enabled: Optional[bool] = Field(default=UNSET, alias="inputEnabled")
    """Indicates whether guardrail evaluation is enabled on the input. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""

    output_enabled: Optional[bool] = Field(default=UNSET, alias="outputEnabled")
    """Indicates whether guardrail evaluation is enabled on the output. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""


class GuardrailPiiEntityDict(TypedDict):
    type_: TypeGuardrailPiiEntityOrStr
    action: ActionAmazonBedrockGuardrailsApiOrStr
    input_action: NotRequired[InputActionGuardrailPiiEntityOrStr]
    output_action: NotRequired[OutputActionGuardrailPiiEntityOrStr]
    input_enabled: NotRequired[bool]
    output_enabled: NotRequired[bool]
