from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_checks_sensitive_information_result_entry import (
    GuardrailChecksSensitiveInformationResultEntry,
    GuardrailChecksSensitiveInformationResultEntryDict,
)


class GuardrailChecksSensitiveInformationResult(SdkBaseModel):
    results: list[GuardrailChecksSensitiveInformationResultEntry]
    """The detected sensitive information entities."""

    truncated: Optional[bool] = UNSET
    """Specifies whether the results were truncated because the number of detected entities exceeded the maximum
    limit."""


class GuardrailChecksSensitiveInformationResultDict(TypedDict):
    results: list[GuardrailChecksSensitiveInformationResultEntryDict]
    truncated: NotRequired[bool]
