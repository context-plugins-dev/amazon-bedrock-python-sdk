from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.decryption_failure import DecryptionFailure
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException
from ..models.unauthorized_exception import UnauthorizedException

GetApiKeyCredentialProviderErrorBody: TypeAlias = (
    DecryptionFailure
    | UnauthorizedException
    | AccessDeniedException
    | ResourceNotFoundException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetApiKeyCredentialProviderError:
    def map(self, status_code: int, content: bytes) -> GetApiKeyCredentialProviderErrorBody:
        match status_code:
            case 400:
                return decode_json[DecryptionFailure](content)
            case 401:
                return decode_json[UnauthorizedException](content)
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


get_api_key_credential_provider_error_mapper: Final[
    ErrorMapper[GetApiKeyCredentialProviderErrorBody]
] = _GetApiKeyCredentialProviderError()
