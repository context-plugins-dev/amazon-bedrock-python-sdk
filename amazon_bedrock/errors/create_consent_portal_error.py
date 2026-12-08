from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bedrock_agentcore_control_validation_exception import BedrockAgentcoreControlValidationException
from ..models.conflict_exception import ConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.throttling_exception import ThrottlingException
from ..models.unauthorized_exception import UnauthorizedException

CreateConsentPortalErrorBody: TypeAlias = (
    BedrockAgentcoreControlValidationException
    | UnauthorizedException
    | ServiceQuotaExceededException
    | AccessDeniedException
    | ResourceNotFoundException
    | ConflictException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateConsentPortalError:
    def map(self, status_code: int, content: bytes) -> CreateConsentPortalErrorBody:
        match status_code:
            case 400:
                return decode_json[BedrockAgentcoreControlValidationException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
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


create_consent_portal_error_mapper: Final[ErrorMapper[CreateConsentPortalErrorBody]] = _CreateConsentPortalError()
