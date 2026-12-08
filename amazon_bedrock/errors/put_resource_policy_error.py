from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.conflict_exception import ConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException

PutResourcePolicyErrorBody: TypeAlias = (
    ConflictException | AccessDeniedException | ThrottlingException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _PutResourcePolicyError:
    def map(self, status_code: int, content: bytes) -> PutResourcePolicyErrorBody:
        match status_code:
            case 400:
                return decode_json[ConflictException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


put_resource_policy_error_mapper: Final[ErrorMapper[PutResourcePolicyErrorBody]] = _PutResourcePolicyError()
