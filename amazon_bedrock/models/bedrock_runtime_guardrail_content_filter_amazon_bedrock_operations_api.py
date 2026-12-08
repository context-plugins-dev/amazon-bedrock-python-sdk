from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_bedrock_runtime_guardrail_content_filter import ActionBedrockRuntimeGuardrailContentFilterOrStr
from .enums.confidence_amazon_bedrock_converse_api import ConfidenceAmazonBedrockConverseApiOrStr
from .enums.filter_strength import FilterStrengthOrStr
from .enums.type_bedrock_runtime_guardrail_content_filter import TypeBedrockRuntimeGuardrailContentFilterOrStr


class BedrockRuntimeGuardrailContentFilterAmazonBedrockOperationsApi(SdkBaseModel):
    type_: TypeBedrockRuntimeGuardrailContentFilterOrStr = Field(alias="type")
    """The guardrail type."""

    confidence: ConfidenceAmazonBedrockConverseApiOrStr
    """The guardrail confidence."""

    filter_strength: Optional[FilterStrengthOrStr] = Field(default=UNSET, alias="filterStrength")
    """The filter strength setting for the guardrail content filter."""

    action: ActionBedrockRuntimeGuardrailContentFilterOrStr
    """The guardrail action."""

    detected: Optional[bool] = UNSET
    """Indicates whether content that breaches the guardrail configuration is detected."""


class BedrockRuntimeGuardrailContentFilterAmazonBedrockOperationsApiDict(TypedDict):
    type_: TypeBedrockRuntimeGuardrailContentFilterOrStr
    confidence: ConfidenceAmazonBedrockConverseApiOrStr
    filter_strength: NotRequired[FilterStrengthOrStr]
    action: ActionBedrockRuntimeGuardrailContentFilterOrStr
    detected: NotRequired[bool]
