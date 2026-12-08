from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.category_guardrail_checks_content_filter_result_entry import (
    CategoryGuardrailChecksContentFilterResultEntryOrStr,
)


class GuardrailChecksContentFilterResultEntry(SdkBaseModel):
    category: CategoryGuardrailChecksContentFilterResultEntryOrStr
    """The content filter category that was evaluated."""

    severity_score: float = Field(alias="severityScore")
    """The severity score for the category, ranging from 0.0 to 1.0. Higher values indicate greater severity."""


class GuardrailChecksContentFilterResultEntryDict(TypedDict):
    category: CategoryGuardrailChecksContentFilterResultEntryOrStr
    severity_score: float
