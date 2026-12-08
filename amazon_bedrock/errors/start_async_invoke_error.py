from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.conflict_exception import ConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.throttling_exception import ThrottlingException

StartAsyncInvokeErrorBody: TypeAlias = (
    ConflictException
    | AccessDeniedException
    | ResourceNotFoundException
    | ThrottlingException
    | InternalServerException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _StartAsyncInvokeError:
    def map(self, status_code: int, content: bytes) -> StartAsyncInvokeErrorBody:
        match status_code:
            case 400:
                return decode_json[ConflictException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


start_async_invoke_error_mapper: Final[ErrorMapper[StartAsyncInvokeErrorBody]] = _StartAsyncInvokeError()
