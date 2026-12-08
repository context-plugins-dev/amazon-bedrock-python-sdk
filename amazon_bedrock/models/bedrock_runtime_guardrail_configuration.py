from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trace_amazon_bedrock_converse_api import TraceAmazonBedrockConverseApiOrStr


class BedrockRuntimeGuardrailConfiguration(SdkBaseModel):
    guardrail_identifier: Optional[str] = Field(default=UNSET, alias="guardrailIdentifier")
    """The identifier for the guardrail."""

    guardrail_version: Optional[str] = Field(default=UNSET, alias="guardrailVersion")
    """The version of the guardrail."""

    trace: Optional[TraceAmazonBedrockConverseApiOrStr] = UNSET
    """The trace behavior for the guardrail."""


class BedrockRuntimeGuardrailConfigurationDict(TypedDict):
    guardrail_identifier: NotRequired[str]
    guardrail_version: NotRequired[str]
    trace: NotRequired[TraceAmazonBedrockConverseApiOrStr]
