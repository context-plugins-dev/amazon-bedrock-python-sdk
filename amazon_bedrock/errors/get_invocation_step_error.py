from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bedrock_agent_runtime_internal_server_exception import BedrockAgentRuntimeInternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

GetInvocationStepErrorBody: TypeAlias = (
    ValidationException
    | AccessDeniedException
    | ResourceNotFoundException
    | ThrottlingException
    | BedrockAgentRuntimeInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetInvocationStepError:
    def map(self, status_code: int, content: bytes) -> GetInvocationStepErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[BedrockAgentRuntimeInternalServerException](content)
            case _:
                return RawError(status_code, content)


get_invocation_step_error_mapper: Final[ErrorMapper[GetInvocationStepErrorBody]] = _GetInvocationStepError()
