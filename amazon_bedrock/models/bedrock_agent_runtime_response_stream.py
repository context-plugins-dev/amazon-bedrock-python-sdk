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
from .bedrock_agent_runtime_payload_part import BedrockAgentRuntimePayloadPart, BedrockAgentRuntimePayloadPartDict
from .conflict_exception import ConflictException, ConflictExceptionDict
from .dependency_failed_exception import DependencyFailedException, DependencyFailedExceptionDict
from .file_part import FilePart, FilePartDict
from .model_not_ready_exception import ModelNotReadyException, ModelNotReadyExceptionDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .return_control_payload import ReturnControlPayload, ReturnControlPayloadDict
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .trace_part import TracePart, TracePartDict
from .validation_exception import ValidationException, ValidationExceptionDict


class BedrockAgentRuntimeResponseStream(SdkBaseModel):
    """Exactly one member is set."""

    chunk: Optional[BedrockAgentRuntimePayloadPart] = UNSET
    trace: Optional[TracePart] = UNSET
    return_control: Optional[ReturnControlPayload] = Field(default=UNSET, alias="returnControl")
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
    model_not_ready_exception: Optional[ModelNotReadyException] = Field(default=UNSET, alias="modelNotReadyException")
    files: Optional[FilePart] = UNSET


class BedrockAgentRuntimeResponseStreamDict(TypedDict):
    chunk: NotRequired[BedrockAgentRuntimePayloadPartDict]
    trace: NotRequired[TracePartDict]
    return_control: NotRequired[ReturnControlPayloadDict]
    internal_server_exception: NotRequired[BedrockAgentRuntimeInternalServerExceptionDict]
    validation_exception: NotRequired[ValidationExceptionDict]
    resource_not_found_exception: NotRequired[ResourceNotFoundExceptionDict]
    service_quota_exceeded_exception: NotRequired[ServiceQuotaExceededExceptionDict]
    throttling_exception: NotRequired[ThrottlingExceptionDict]
    access_denied_exception: NotRequired[AccessDeniedExceptionDict]
    conflict_exception: NotRequired[ConflictExceptionDict]
    dependency_failed_exception: NotRequired[DependencyFailedExceptionDict]
    bad_gateway_exception: NotRequired[BadGatewayExceptionDict]
    model_not_ready_exception: NotRequired[ModelNotReadyExceptionDict]
    files: NotRequired[FilePartDict]
