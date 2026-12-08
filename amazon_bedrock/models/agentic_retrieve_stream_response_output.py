from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .agentic_retrieve_response_event import AgenticRetrieveResponseEvent, AgenticRetrieveResponseEventDict
from .agentic_retrieve_result_event import AgenticRetrieveResultEvent, AgenticRetrieveResultEventDict
from .agentic_retrieve_trace_event import AgenticRetrieveTraceEvent, AgenticRetrieveTraceEventDict
from .bad_gateway_exception import BadGatewayException, BadGatewayExceptionDict
from .bedrock_agent_runtime_internal_server_exception import (
    BedrockAgentRuntimeInternalServerException,
    BedrockAgentRuntimeInternalServerExceptionDict,
)
from .conflict_exception import ConflictException, ConflictExceptionDict
from .dependency_failed_exception import DependencyFailedException, DependencyFailedExceptionDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .validation_exception import ValidationException, ValidationExceptionDict


class AgenticRetrieveStreamResponseOutput(SdkBaseModel):
    """Exactly one member is set."""

    result: Optional[AgenticRetrieveResultEvent] = UNSET
    trace_event: Optional[AgenticRetrieveTraceEvent] = Field(default=UNSET, alias="traceEvent")
    response_event: Optional[AgenticRetrieveResponseEvent] = Field(default=UNSET, alias="responseEvent")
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


class AgenticRetrieveStreamResponseOutputDict(TypedDict):
    result: NotRequired[AgenticRetrieveResultEventDict]
    trace_event: NotRequired[AgenticRetrieveTraceEventDict]
    response_event: NotRequired[AgenticRetrieveResponseEventDict]
    internal_server_exception: NotRequired[BedrockAgentRuntimeInternalServerExceptionDict]
    validation_exception: NotRequired[ValidationExceptionDict]
    resource_not_found_exception: NotRequired[ResourceNotFoundExceptionDict]
    service_quota_exceeded_exception: NotRequired[ServiceQuotaExceededExceptionDict]
    throttling_exception: NotRequired[ThrottlingExceptionDict]
    access_denied_exception: NotRequired[AccessDeniedExceptionDict]
    conflict_exception: NotRequired[ConflictExceptionDict]
    dependency_failed_exception: NotRequired[DependencyFailedExceptionDict]
    bad_gateway_exception: NotRequired[BadGatewayExceptionDict]
