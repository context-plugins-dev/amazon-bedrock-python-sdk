from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bedrock_agent_runtime_internal_server_exception import BedrockAgentRuntimeInternalServerException
from ..models.conflict_exception import ConflictException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

DeleteSessionErrorBody: TypeAlias = (
    ValidationException
    | AccessDeniedException
    | ResourceNotFoundException
    | ConflictException
    | ThrottlingException
    | BedrockAgentRuntimeInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteSessionError:
    def map(self, status_code: int, content: bytes) -> DeleteSessionErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[BedrockAgentRuntimeInternalServerException](content)
            case _:
                return RawError(status_code, content)


delete_session_error_mapper: Final[ErrorMapper[DeleteSessionErrorBody]] = _DeleteSessionError()
