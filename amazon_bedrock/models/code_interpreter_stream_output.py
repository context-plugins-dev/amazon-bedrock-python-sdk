from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .bedrock_agentcore_validation_exception import (
    BedrockAgentcoreValidationException,
    BedrockAgentcoreValidationExceptionDict,
)
from .code_interpreter_result import CodeInterpreterResult, CodeInterpreterResultDict
from .conflict_exception import ConflictException, ConflictExceptionDict
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict


class CodeInterpreterStreamOutput(SdkBaseModel):
    """Exactly one member is set."""

    result: Optional[CodeInterpreterResult] = UNSET
    access_denied_exception: Optional[AccessDeniedException] = Field(default=UNSET, alias="accessDeniedException")
    conflict_exception: Optional[ConflictException] = Field(default=UNSET, alias="conflictException")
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


class CodeInterpreterStreamOutputDict(TypedDict):
    result: NotRequired[CodeInterpreterResultDict]
    access_denied_exception: NotRequired[AccessDeniedExceptionDict]
    conflict_exception: NotRequired[ConflictExceptionDict]
    internal_server_exception: NotRequired[InternalServerExceptionDict]
    resource_not_found_exception: NotRequired[ResourceNotFoundExceptionDict]
    service_quota_exceeded_exception: NotRequired[ServiceQuotaExceededExceptionDict]
    throttling_exception: NotRequired[ThrottlingExceptionDict]
    validation_exception: NotRequired[BedrockAgentcoreValidationExceptionDict]
