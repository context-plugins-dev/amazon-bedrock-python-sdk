from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_bedrock_guardrail_configuration import (
    AgenticRetrieveBedrockGuardrailConfiguration,
    AgenticRetrieveBedrockGuardrailConfigurationDict,
)


class AgenticRetrievePolicyConfiguration(SdkBaseModel):
    bedrock_guardrail_configuration: Optional[AgenticRetrieveBedrockGuardrailConfiguration] = Field(
        default=UNSET, alias="bedrockGuardrailConfiguration"
    )


class AgenticRetrievePolicyConfigurationDict(TypedDict):
    bedrock_guardrail_configuration: NotRequired[AgenticRetrieveBedrockGuardrailConfigurationDict]
