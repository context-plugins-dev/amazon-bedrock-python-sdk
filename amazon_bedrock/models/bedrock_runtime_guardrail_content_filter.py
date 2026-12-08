from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_amazon_bedrock_converse_api import ActionAmazonBedrockConverseApiOrStr
from .enums.confidence_amazon_bedrock_converse_api import ConfidenceAmazonBedrockConverseApiOrStr
from .enums.filter_strength import FilterStrengthOrStr
from .enums.type_amazon_bedrock_converse_api import TypeAmazonBedrockConverseApiOrStr


class BedrockRuntimeGuardrailContentFilter(SdkBaseModel):
    type_: TypeAmazonBedrockConverseApiOrStr = Field(alias="type")
    """The guardrail type."""

    confidence: ConfidenceAmazonBedrockConverseApiOrStr
    """The guardrail confidence."""

    filter_strength: Optional[FilterStrengthOrStr] = Field(default=UNSET, alias="filterStrength")
    """The filter strength setting for the guardrail content filter."""

    action: ActionAmazonBedrockConverseApiOrStr
    """The guardrail action."""

    detected: Optional[bool] = UNSET
    """Indicates whether content that breaches the guardrail configuration is detected."""


class BedrockRuntimeGuardrailContentFilterDict(TypedDict):
    type_: TypeAmazonBedrockConverseApiOrStr
    confidence: ConfidenceAmazonBedrockConverseApiOrStr
    filter_strength: NotRequired[FilterStrengthOrStr]
    action: ActionAmazonBedrockConverseApiOrStr
    detected: NotRequired[bool]
