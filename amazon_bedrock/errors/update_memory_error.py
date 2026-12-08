from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bedrock_agentcore_control_service_exception import BedrockAgentcoreControlServiceException
from ..models.bedrock_agentcore_control_throttled_exception import BedrockAgentcoreControlThrottledException
from ..models.bedrock_agentcore_control_validation_exception import BedrockAgentcoreControlValidationException
from ..models.conflict_exception import ConflictException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException

UpdateMemoryErrorBody: TypeAlias = (
    BedrockAgentcoreControlValidationException
    | ServiceQuotaExceededException
    | AccessDeniedException
    | ResourceNotFoundException
    | ConflictException
    | BedrockAgentcoreControlThrottledException
    | BedrockAgentcoreControlServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateMemoryError:
    def map(self, status_code: int, content: bytes) -> UpdateMemoryErrorBody:
        match status_code:
            case 400:
                return decode_json[BedrockAgentcoreControlValidationException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[BedrockAgentcoreControlThrottledException](content)
            case 500:
                return decode_json[BedrockAgentcoreControlServiceException](content)
            case _:
                return RawError(status_code, content)


update_memory_error_mapper: Final[ErrorMapper[UpdateMemoryErrorBody]] = _UpdateMemoryError()
