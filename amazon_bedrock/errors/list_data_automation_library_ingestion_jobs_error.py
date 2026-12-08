from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bedrock_data_automation_validation_exception import BedrockDataAutomationValidationException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

ListDataAutomationLibraryIngestionJobsErrorBody: TypeAlias = (
    BedrockDataAutomationValidationException
    | AccessDeniedException
    | ResourceNotFoundException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListDataAutomationLibraryIngestionJobsError:
    def map(self, status_code: int, content: bytes) -> ListDataAutomationLibraryIngestionJobsErrorBody:
        match status_code:
            case 400:
                return decode_json[BedrockDataAutomationValidationException](content)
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


list_data_automation_library_ingestion_jobs_error_mapper: Final[
    ErrorMapper[ListDataAutomationLibraryIngestionJobsErrorBody]
] = _ListDataAutomationLibraryIngestionJobsError()
