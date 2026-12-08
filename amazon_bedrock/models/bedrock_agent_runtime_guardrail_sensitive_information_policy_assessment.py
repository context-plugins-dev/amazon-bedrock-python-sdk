from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_guardrail_pii_entity_filter import (
    BedrockAgentRuntimeGuardrailPiiEntityFilter,
    BedrockAgentRuntimeGuardrailPiiEntityFilterDict,
)
from .bedrock_agent_runtime_guardrail_regex_filter import (
    BedrockAgentRuntimeGuardrailRegexFilter,
    BedrockAgentRuntimeGuardrailRegexFilterDict,
)


class BedrockAgentRuntimeGuardrailSensitiveInformationPolicyAssessment(SdkBaseModel):
    pii_entities: Optional[list[BedrockAgentRuntimeGuardrailPiiEntityFilter]] = Field(
        default=UNSET, alias="piiEntities"
    )
    """The details of the PII entities used in the sensitive policy assessment for the Guardrail."""

    regexes: Optional[list[BedrockAgentRuntimeGuardrailRegexFilter]] = UNSET
    """The details of the regexes used in the sensitive policy assessment for the Guardrail."""


class BedrockAgentRuntimeGuardrailSensitiveInformationPolicyAssessmentDict(TypedDict):
    pii_entities: NotRequired[list[BedrockAgentRuntimeGuardrailPiiEntityFilterDict]]
    regexes: NotRequired[list[BedrockAgentRuntimeGuardrailRegexFilterDict]]
