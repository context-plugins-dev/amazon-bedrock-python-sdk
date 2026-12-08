from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bedrock_agent_validation_exception import BedrockAgentValidationException
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException

ListRetrievalInstructionsErrorBody: TypeAlias = (
    BedrockAgentValidationException | AccessDeniedException | ThrottlingException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListRetrievalInstructionsError:
    def map(self, status_code: int, content: bytes) -> ListRetrievalInstructionsErrorBody:
        match status_code:
            case 400:
                return decode_json[BedrockAgentValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


list_retrieval_instructions_error_mapper: Final[
    ErrorMapper[ListRetrievalInstructionsErrorBody]
] = _ListRetrievalInstructionsError()
