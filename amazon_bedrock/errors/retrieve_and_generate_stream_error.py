from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bad_gateway_exception import BadGatewayException
from ..models.bedrock_agent_runtime_internal_server_exception import BedrockAgentRuntimeInternalServerException
from ..models.conflict_exception import ConflictException
from ..models.dependency_failed_exception import DependencyFailedException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.throttling_exception import ThrottlingException

RetrieveAndGenerateStreamErrorBody: TypeAlias = (
    ServiceQuotaExceededException
    | AccessDeniedException
    | ResourceNotFoundException
    | ConflictException
    | DependencyFailedException
    | ThrottlingException
    | BedrockAgentRuntimeInternalServerException
    | BadGatewayException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _RetrieveAndGenerateStreamError:
    def map(self, status_code: int, content: bytes) -> RetrieveAndGenerateStreamErrorBody:
        match status_code:
            case 400:
                return decode_json[ServiceQuotaExceededException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 424:
                return decode_json[DependencyFailedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[BedrockAgentRuntimeInternalServerException](content)
            case 502:
                return decode_json[BadGatewayException](content)
            case _:
                return RawError(status_code, content)


retrieve_and_generate_stream_error_mapper: Final[
    ErrorMapper[RetrieveAndGenerateStreamErrorBody]
] = _RetrieveAndGenerateStreamError()
