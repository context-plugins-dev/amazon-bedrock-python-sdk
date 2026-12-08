from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDataAutomationStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDataAutomationStatusError:
    def map(self, status_code: int, content: bytes) -> GetDataAutomationStatusErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_data_automation_status_error_mapper: Final[
    ErrorMapper[GetDataAutomationStatusErrorBody]
] = _GetDataAutomationStatusError()
