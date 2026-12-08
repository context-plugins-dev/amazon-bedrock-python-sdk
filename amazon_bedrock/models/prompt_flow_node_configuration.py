from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_guardrail_configuration import (
    BedrockAgentGuardrailConfiguration,
    BedrockAgentGuardrailConfigurationDict,
)
from .prompt_flow_node_source_configuration import (
    PromptFlowNodeSourceConfiguration,
    PromptFlowNodeSourceConfigurationDict,
)


class PromptFlowNodeConfiguration(SdkBaseModel):
    source_configuration: PromptFlowNodeSourceConfiguration = Field(alias="sourceConfiguration")
    """Exactly one member is set."""

    guardrail_configuration: Optional[BedrockAgentGuardrailConfiguration] = Field(
        default=UNSET, alias="guardrailConfiguration"
    )


class PromptFlowNodeConfigurationDict(TypedDict):
    source_configuration: PromptFlowNodeSourceConfigurationDict
    guardrail_configuration: NotRequired[BedrockAgentGuardrailConfigurationDict]
