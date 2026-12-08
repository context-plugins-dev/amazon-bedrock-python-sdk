from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .analyze_prompt_event import AnalyzePromptEvent, AnalyzePromptEventDict
from .bad_gateway_exception import BadGatewayException, BadGatewayExceptionDict
from .bedrock_agent_runtime_internal_server_exception import (
    BedrockAgentRuntimeInternalServerException,
    BedrockAgentRuntimeInternalServerExceptionDict,
)
from .dependency_failed_exception import DependencyFailedException, DependencyFailedExceptionDict
from .optimized_prompt_event import OptimizedPromptEvent, OptimizedPromptEventDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .validation_exception import ValidationException, ValidationExceptionDict


class OptimizedPromptStream(SdkBaseModel):
    """Exactly one member is set."""

    optimized_prompt_event: Optional[OptimizedPromptEvent] = Field(default=UNSET, alias="optimizedPromptEvent")
    analyze_prompt_event: Optional[AnalyzePromptEvent] = Field(default=UNSET, alias="analyzePromptEvent")
    internal_server_exception: Optional[BedrockAgentRuntimeInternalServerException] = Field(
        default=UNSET, alias="internalServerException"
    )
    throttling_exception: Optional[ThrottlingException] = Field(default=UNSET, alias="throttlingException")
    validation_exception: Optional[ValidationException] = Field(default=UNSET, alias="validationException")
    dependency_failed_exception: Optional[DependencyFailedException] = Field(
        default=UNSET, alias="dependencyFailedException"
    )
    access_denied_exception: Optional[AccessDeniedException] = Field(default=UNSET, alias="accessDeniedException")
    bad_gateway_exception: Optional[BadGatewayException] = Field(default=UNSET, alias="badGatewayException")


class OptimizedPromptStreamDict(TypedDict):
    optimized_prompt_event: NotRequired[OptimizedPromptEventDict]
    analyze_prompt_event: NotRequired[AnalyzePromptEventDict]
    internal_server_exception: NotRequired[BedrockAgentRuntimeInternalServerExceptionDict]
    throttling_exception: NotRequired[ThrottlingExceptionDict]
    validation_exception: NotRequired[ValidationExceptionDict]
    dependency_failed_exception: NotRequired[DependencyFailedExceptionDict]
    access_denied_exception: NotRequired[AccessDeniedExceptionDict]
    bad_gateway_exception: NotRequired[BadGatewayExceptionDict]
