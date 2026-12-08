from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

InvokeDataAutomationAsyncErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _InvokeDataAutomationAsyncError:
    def map(self, status_code: int, content: bytes) -> InvokeDataAutomationAsyncErrorBody:
        match status_code:
            case 400 | 402 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


invoke_data_automation_async_error_mapper: Final[
    ErrorMapper[InvokeDataAutomationAsyncErrorBody]
] = _InvokeDataAutomationAsyncError()
