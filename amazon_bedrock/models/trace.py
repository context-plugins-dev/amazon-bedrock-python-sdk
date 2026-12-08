from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_orchestration_trace import CustomOrchestrationTrace, CustomOrchestrationTraceDict
from .failure_trace import FailureTrace, FailureTraceDict
from .guardrail_trace import GuardrailTrace, GuardrailTraceDict
from .orchestration_trace import OrchestrationTrace, OrchestrationTraceDict
from .post_processing_trace import PostProcessingTrace, PostProcessingTraceDict
from .pre_processing_trace import PreProcessingTrace, PreProcessingTraceDict
from .routing_classifier_trace import RoutingClassifierTrace, RoutingClassifierTraceDict


class Trace(SdkBaseModel):
    """Exactly one member is set."""

    guardrail_trace: Optional[GuardrailTrace] = Field(default=UNSET, alias="guardrailTrace")
    pre_processing_trace: Optional[PreProcessingTrace] = Field(default=UNSET, alias="preProcessingTrace")
    """Exactly one member is set."""

    orchestration_trace: Optional[OrchestrationTrace] = Field(default=UNSET, alias="orchestrationTrace")
    """Exactly one member is set."""

    post_processing_trace: Optional[PostProcessingTrace] = Field(default=UNSET, alias="postProcessingTrace")
    """Exactly one member is set."""

    routing_classifier_trace: Optional[RoutingClassifierTrace] = Field(default=UNSET, alias="routingClassifierTrace")
    """Exactly one member is set."""

    failure_trace: Optional[FailureTrace] = Field(default=UNSET, alias="failureTrace")
    custom_orchestration_trace: Optional[CustomOrchestrationTrace] = Field(
        default=UNSET, alias="customOrchestrationTrace"
    )


class TraceDict(TypedDict):
    guardrail_trace: NotRequired[GuardrailTraceDict]
    pre_processing_trace: NotRequired[PreProcessingTraceDict]
    orchestration_trace: NotRequired[OrchestrationTraceDict]
    post_processing_trace: NotRequired[PostProcessingTraceDict]
    routing_classifier_trace: NotRequired[RoutingClassifierTraceDict]
    failure_trace: NotRequired[FailureTraceDict]
    custom_orchestration_trace: NotRequired[CustomOrchestrationTraceDict]
