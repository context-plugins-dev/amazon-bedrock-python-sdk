from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_trace_assessment import GuardrailTraceAssessment, GuardrailTraceAssessmentDict
from .prompt_router_trace import PromptRouterTrace, PromptRouterTraceDict


class ConverseTrace(SdkBaseModel):
    guardrail: Optional[GuardrailTraceAssessment] = UNSET
    prompt_router: Optional[PromptRouterTrace] = Field(default=UNSET, alias="promptRouter")


class ConverseTraceDict(TypedDict):
    guardrail: NotRequired[GuardrailTraceAssessmentDict]
    prompt_router: NotRequired[PromptRouterTraceDict]
