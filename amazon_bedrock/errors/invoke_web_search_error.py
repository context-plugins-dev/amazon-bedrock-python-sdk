from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bedrock_agentcore_service_unavailable_exception import BedrockAgentcoreServiceUnavailableException
from ..models.bedrock_agentcore_validation_exception import BedrockAgentcoreValidationException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

InvokeWebSearchErrorBody: TypeAlias = (
    BedrockAgentcoreValidationException
    | AccessDeniedException
    | ResourceNotFoundException
    | ThrottlingException
    | InternalServerException
    | BedrockAgentcoreServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _InvokeWebSearchError:
    def map(self, status_code: int, content: bytes) -> InvokeWebSearchErrorBody:
        match status_code:
            case 400:
                return decode_json[BedrockAgentcoreValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case 503:
                return decode_json[BedrockAgentcoreServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


invoke_web_search_error_mapper: Final[ErrorMapper[InvokeWebSearchErrorBody]] = _InvokeWebSearchError()
