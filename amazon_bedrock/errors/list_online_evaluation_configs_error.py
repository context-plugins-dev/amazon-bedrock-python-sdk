from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bedrock_agentcore_control_validation_exception import BedrockAgentcoreControlValidationException
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException

ListOnlineEvaluationConfigsErrorBody: TypeAlias = (
    BedrockAgentcoreControlValidationException
    | AccessDeniedException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListOnlineEvaluationConfigsError:
    def map(self, status_code: int, content: bytes) -> ListOnlineEvaluationConfigsErrorBody:
        match status_code:
            case 400:
                return decode_json[BedrockAgentcoreControlValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


list_online_evaluation_configs_error_mapper: Final[
    ErrorMapper[ListOnlineEvaluationConfigsErrorBody]
] = _ListOnlineEvaluationConfigsError()
