from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .guardrail_checks_content_filter_result_entry import (
    GuardrailChecksContentFilterResultEntry,
    GuardrailChecksContentFilterResultEntryDict,
)


class GuardrailChecksContentFilterResult(SdkBaseModel):
    results: list[GuardrailChecksContentFilterResultEntry]
    """The per-category content filter results."""


class GuardrailChecksContentFilterResultDict(TypedDict):
    results: list[GuardrailChecksContentFilterResultEntryDict]
