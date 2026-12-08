from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.invalid_input_exception import InvalidInputException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_exception import ServiceException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.throttled_exception import ThrottledException

ListSessionsAmazonBedrockSessionsApiErrorBody: TypeAlias = (
    InvalidInputException
    | ServiceQuotaExceededException
    | AccessDeniedException
    | ResourceNotFoundException
    | ThrottledException
    | ServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListSessionsAmazonBedrockSessionsApiError:
    def map(self, status_code: int, content: bytes) -> ListSessionsAmazonBedrockSessionsApiErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidInputException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottledException](content)
            case 500:
                return decode_json[ServiceException](content)
            case _:
                return RawError(status_code, content)


list_sessions_amazon_bedrock_sessions_api_error_mapper: Final[
    ErrorMapper[ListSessionsAmazonBedrockSessionsApiErrorBody]
] = _ListSessionsAmazonBedrockSessionsApiError()
