from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_bedrock_agent_runtime_guardrail_topic import ActionBedrockAgentRuntimeGuardrailTopicOrStr
from .enums.type_bedrock_agent_runtime_guardrail_topic import TypeBedrockAgentRuntimeGuardrailTopicOrStr


class BedrockAgentRuntimeGuardrailTopicAmazonBedrockOperationsApi(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name details on a specific topic in the Guardrail."""

    type_: Optional[TypeBedrockAgentRuntimeGuardrailTopicOrStr] = Field(default=UNSET, alias="type")
    """The type details on a specific topic in the Guardrail."""

    action: Optional[ActionBedrockAgentRuntimeGuardrailTopicOrStr] = UNSET
    """The action details on a specific topic in the Guardrail."""


class BedrockAgentRuntimeGuardrailTopicAmazonBedrockOperationsApiDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[TypeBedrockAgentRuntimeGuardrailTopicOrStr]
    action: NotRequired[ActionBedrockAgentRuntimeGuardrailTopicOrStr]
