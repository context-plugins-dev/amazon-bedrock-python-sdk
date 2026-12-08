from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .bad_gateway_exception import BadGatewayException, BadGatewayExceptionDict
from .bedrock_agent_runtime_internal_server_exception import (
    BedrockAgentRuntimeInternalServerException,
    BedrockAgentRuntimeInternalServerExceptionDict,
)
from .conflict_exception import ConflictException, ConflictExceptionDict
from .dependency_failed_exception import DependencyFailedException, DependencyFailedExceptionDict
from .flow_completion_event import FlowCompletionEvent, FlowCompletionEventDict
from .flow_multi_turn_input_request_event import FlowMultiTurnInputRequestEvent, FlowMultiTurnInputRequestEventDict
from .flow_output_event import FlowOutputEvent, FlowOutputEventDict
from .flow_trace_event import FlowTraceEvent, FlowTraceEventDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .validation_exception import ValidationException, ValidationExceptionDict


class FlowResponseStream(SdkBaseModel):
    """Exactly one member is set."""

    flow_output_event: Optional[FlowOutputEvent] = Field(default=UNSET, alias="flowOutputEvent")
    flow_completion_event: Optional[FlowCompletionEvent] = Field(default=UNSET, alias="flowCompletionEvent")
    flow_trace_event: Optional[FlowTraceEvent] = Field(default=UNSET, alias="flowTraceEvent")
    internal_server_exception: Optional[BedrockAgentRuntimeInternalServerException] = Field(
        default=UNSET, alias="internalServerException"
    )
    validation_exception: Optional[ValidationException] = Field(default=UNSET, alias="validationException")
    resource_not_found_exception: Optional[ResourceNotFoundException] = Field(
        default=UNSET, alias="resourceNotFoundException"
    )
    service_quota_exceeded_exception: Optional[ServiceQuotaExceededException] = Field(
        default=UNSET, alias="serviceQuotaExceededException"
    )
    throttling_exception: Optional[ThrottlingException] = Field(default=UNSET, alias="throttlingException")
    access_denied_exception: Optional[AccessDeniedException] = Field(default=UNSET, alias="accessDeniedException")
    conflict_exception: Optional[ConflictException] = Field(default=UNSET, alias="conflictException")
    dependency_failed_exception: Optional[DependencyFailedException] = Field(
        default=UNSET, alias="dependencyFailedException"
    )
    bad_gateway_exception: Optional[BadGatewayException] = Field(default=UNSET, alias="badGatewayException")
    flow_multi_turn_input_request_event: Optional[FlowMultiTurnInputRequestEvent] = Field(
        default=UNSET, alias="flowMultiTurnInputRequestEvent"
    )


class FlowResponseStreamDict(TypedDict):
    flow_output_event: NotRequired[FlowOutputEventDict]
    flow_completion_event: NotRequired[FlowCompletionEventDict]
    flow_trace_event: NotRequired[FlowTraceEventDict]
    internal_server_exception: NotRequired[BedrockAgentRuntimeInternalServerExceptionDict]
    validation_exception: NotRequired[ValidationExceptionDict]
    resource_not_found_exception: NotRequired[ResourceNotFoundExceptionDict]
    service_quota_exceeded_exception: NotRequired[ServiceQuotaExceededExceptionDict]
    throttling_exception: NotRequired[ThrottlingExceptionDict]
    access_denied_exception: NotRequired[AccessDeniedExceptionDict]
    conflict_exception: NotRequired[ConflictExceptionDict]
    dependency_failed_exception: NotRequired[DependencyFailedExceptionDict]
    bad_gateway_exception: NotRequired[BadGatewayExceptionDict]
    flow_multi_turn_input_request_event: NotRequired[FlowMultiTurnInputRequestEventDict]
