from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_bedrock_agent_runtime_guardrail_content_filter import (
    ActionBedrockAgentRuntimeGuardrailContentFilterOrStr,
)
from .enums.confidence_bedrock_agent_runtime_guardrail_content_filter import (
    ConfidenceBedrockAgentRuntimeGuardrailContentFilterOrStr,
)
from .enums.type_bedrock_agent_runtime_guardrail_content_filter import (
    TypeBedrockAgentRuntimeGuardrailContentFilterOrStr,
)


class BedrockAgentRuntimeGuardrailContentFilterAmazonBedrockOperationsApi(SdkBaseModel):
    type_: Optional[TypeBedrockAgentRuntimeGuardrailContentFilterOrStr] = Field(default=UNSET, alias="type")
    """The type of content detected in the filter by the Guardrail."""

    confidence: Optional[ConfidenceBedrockAgentRuntimeGuardrailContentFilterOrStr] = UNSET
    """The confidence level regarding the content detected in the filter by the Guardrail."""

    action: Optional[ActionBedrockAgentRuntimeGuardrailContentFilterOrStr] = UNSET
    """The action placed on the content by the Guardrail filter."""


class BedrockAgentRuntimeGuardrailContentFilterAmazonBedrockOperationsApiDict(TypedDict):
    type_: NotRequired[TypeBedrockAgentRuntimeGuardrailContentFilterOrStr]
    confidence: NotRequired[ConfidenceBedrockAgentRuntimeGuardrailContentFilterOrStr]
    action: NotRequired[ActionBedrockAgentRuntimeGuardrailContentFilterOrStr]
