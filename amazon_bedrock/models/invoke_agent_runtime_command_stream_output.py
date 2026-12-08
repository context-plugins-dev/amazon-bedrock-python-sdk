from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .bedrock_agentcore_validation_exception import (
    BedrockAgentcoreValidationException,
    BedrockAgentcoreValidationExceptionDict,
)
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .response_chunk import ResponseChunk, ResponseChunkDict
from .runtime_client_error import RuntimeClientError, RuntimeClientErrorDict
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict


class InvokeAgentRuntimeCommandStreamOutput(SdkBaseModel):
    """Exactly one member is set."""

    chunk: Optional[ResponseChunk] = UNSET
    access_denied_exception: Optional[AccessDeniedException] = Field(default=UNSET, alias="accessDeniedException")
    internal_server_exception: Optional[InternalServerException] = Field(default=UNSET, alias="internalServerException")
    resource_not_found_exception: Optional[ResourceNotFoundException] = Field(
        default=UNSET, alias="resourceNotFoundException"
    )
    service_quota_exceeded_exception: Optional[ServiceQuotaExceededException] = Field(
        default=UNSET, alias="serviceQuotaExceededException"
    )
    throttling_exception: Optional[ThrottlingException] = Field(default=UNSET, alias="throttlingException")
    validation_exception: Optional[BedrockAgentcoreValidationException] = Field(
        default=UNSET, alias="validationException"
    )
    runtime_client_error: Optional[RuntimeClientError] = Field(default=UNSET, alias="runtimeClientError")


class InvokeAgentRuntimeCommandStreamOutputDict(TypedDict):
    chunk: NotRequired[ResponseChunkDict]
    access_denied_exception: NotRequired[AccessDeniedExceptionDict]
    internal_server_exception: NotRequired[InternalServerExceptionDict]
    resource_not_found_exception: NotRequired[ResourceNotFoundExceptionDict]
    service_quota_exceeded_exception: NotRequired[ServiceQuotaExceededExceptionDict]
    throttling_exception: NotRequired[ThrottlingExceptionDict]
    validation_exception: NotRequired[BedrockAgentcoreValidationExceptionDict]
    runtime_client_error: NotRequired[RuntimeClientErrorDict]
