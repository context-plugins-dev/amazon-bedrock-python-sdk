from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_guardrail_assessment import (
    BedrockAgentRuntimeGuardrailAssessment,
    BedrockAgentRuntimeGuardrailAssessmentDict,
)
from .enums.action_guardrail_trace import ActionGuardrailTraceOrStr
from .metadata import Metadata, MetadataDict


class GuardrailTrace(SdkBaseModel):
    action: Optional[ActionGuardrailTraceOrStr] = UNSET
    """The trace action details used with the Guardrail."""

    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """The details of the trace Id used in the Guardrail Trace."""

    input_assessments: Optional[list[BedrockAgentRuntimeGuardrailAssessment]] = Field(
        default=UNSET, alias="inputAssessments"
    )
    """The details of the input assessments used in the Guardrail Trace."""

    output_assessments: Optional[list[BedrockAgentRuntimeGuardrailAssessment]] = Field(
        default=UNSET, alias="outputAssessments"
    )
    """The details of the output assessments used in the Guardrail Trace."""

    metadata: Optional[Metadata] = UNSET


class GuardrailTraceDict(TypedDict):
    action: NotRequired[ActionGuardrailTraceOrStr]
    trace_id: NotRequired[str]
    input_assessments: NotRequired[list[BedrockAgentRuntimeGuardrailAssessmentDict]]
    output_assessments: NotRequired[list[BedrockAgentRuntimeGuardrailAssessmentDict]]
    metadata: NotRequired[MetadataDict]
