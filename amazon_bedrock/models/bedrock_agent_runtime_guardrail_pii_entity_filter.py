from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_bedrock_agent_runtime_guardrail_pii_entity_filter import (
    ActionBedrockAgentRuntimeGuardrailPiiEntityFilterOrStr,
)
from .enums.type_bedrock_agent_runtime_guardrail_pii_entity_filter import (
    TypeBedrockAgentRuntimeGuardrailPiiEntityFilterOrStr,
)


class BedrockAgentRuntimeGuardrailPiiEntityFilter(SdkBaseModel):
    type_: Optional[TypeBedrockAgentRuntimeGuardrailPiiEntityFilterOrStr] = Field(default=UNSET, alias="type")
    """The type of PII the Guardrail filter has identified and removed."""

    match: Optional[str] = UNSET
    """The match to settings in the Guardrail filter to identify and remove PII."""

    action: Optional[ActionBedrockAgentRuntimeGuardrailPiiEntityFilterOrStr] = UNSET
    """The action of the Guardrail filter to identify and remove PII."""


class BedrockAgentRuntimeGuardrailPiiEntityFilterDict(TypedDict):
    type_: NotRequired[TypeBedrockAgentRuntimeGuardrailPiiEntityFilterOrStr]
    match: NotRequired[str]
    action: NotRequired[ActionBedrockAgentRuntimeGuardrailPiiEntityFilterOrStr]
