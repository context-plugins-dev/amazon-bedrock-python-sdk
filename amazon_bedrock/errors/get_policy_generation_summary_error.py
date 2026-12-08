from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bedrock_agentcore_control_validation_exception import BedrockAgentcoreControlValidationException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

GetPolicyGenerationSummaryErrorBody: TypeAlias = (
    BedrockAgentcoreControlValidationException
    | AccessDeniedException
    | ResourceNotFoundException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetPolicyGenerationSummaryError:
    def map(self, status_code: int, content: bytes) -> GetPolicyGenerationSummaryErrorBody:
        match status_code:
            case 400:
                return decode_json[BedrockAgentcoreControlValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


get_policy_generation_summary_error_mapper: Final[
    ErrorMapper[GetPolicyGenerationSummaryErrorBody]
] = _GetPolicyGenerationSummaryError()
