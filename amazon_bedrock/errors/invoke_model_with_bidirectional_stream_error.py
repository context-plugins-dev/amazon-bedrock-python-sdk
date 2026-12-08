from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.model_error_exception import ModelErrorException
from ..models.model_not_ready_exception import ModelNotReadyException
from ..models.model_timeout_exception import ModelTimeoutException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.service_unavailable_exception import ServiceUnavailableException

InvokeModelWithBidirectionalStreamErrorBody: TypeAlias = (
    ServiceQuotaExceededException
    | AccessDeniedException
    | ResourceNotFoundException
    | ModelTimeoutException
    | ModelErrorException
    | ModelNotReadyException
    | InternalServerException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _InvokeModelWithBidirectionalStreamError:
    def map(self, status_code: int, content: bytes) -> InvokeModelWithBidirectionalStreamErrorBody:
        match status_code:
            case 400:
                return decode_json[ServiceQuotaExceededException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 408:
                return decode_json[ModelTimeoutException](content)
            case 424:
                return decode_json[ModelErrorException](content)
            case 429:
                return decode_json[ModelNotReadyException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


invoke_model_with_bidirectional_stream_error_mapper: Final[
    ErrorMapper[InvokeModelWithBidirectionalStreamErrorBody]
] = _InvokeModelWithBidirectionalStreamError()
