from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bedrock_data_automation_validation_exception import BedrockDataAutomationValidationException
from ..models.conflict_exception import ConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

DeleteDataAutomationLibraryErrorBody: TypeAlias = (
    BedrockDataAutomationValidationException
    | AccessDeniedException
    | ResourceNotFoundException
    | ConflictException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteDataAutomationLibraryError:
    def map(self, status_code: int, content: bytes) -> DeleteDataAutomationLibraryErrorBody:
        match status_code:
            case 400:
                return decode_json[BedrockDataAutomationValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


delete_data_automation_library_error_mapper: Final[
    ErrorMapper[DeleteDataAutomationLibraryErrorBody]
] = _DeleteDataAutomationLibraryError()
