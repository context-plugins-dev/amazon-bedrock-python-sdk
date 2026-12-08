from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

InvokeGuardrailChecksErrorBody: TypeAlias = (
    ValidationException
    | AccessDeniedException
    | ThrottlingException
    | InternalServerException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _InvokeGuardrailChecksError:
    def map(self, status_code: int, content: bytes) -> InvokeGuardrailChecksErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


invoke_guardrail_checks_error_mapper: Final[ErrorMapper[InvokeGuardrailChecksErrorBody]] = _InvokeGuardrailChecksError()
