from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bedrock_data_automation_validation_exception import BedrockDataAutomationValidationException
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException

ListDataAutomationLibrariesErrorBody: TypeAlias = (
    BedrockDataAutomationValidationException
    | AccessDeniedException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListDataAutomationLibrariesError:
    def map(self, status_code: int, content: bytes) -> ListDataAutomationLibrariesErrorBody:
        match status_code:
            case 400:
                return decode_json[BedrockDataAutomationValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


list_data_automation_libraries_error_mapper: Final[
    ErrorMapper[ListDataAutomationLibrariesErrorBody]
] = _ListDataAutomationLibrariesError()
