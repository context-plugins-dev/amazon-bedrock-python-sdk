from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailTextCharactersCoverage(SdkBaseModel):
    guarded: Optional[int] = UNSET
    """The text characters that were guarded by the guardrail coverage."""

    total: Optional[int] = UNSET
    """The total text characters by the guardrail coverage."""


class GuardrailTextCharactersCoverageDict(TypedDict):
    guarded: NotRequired[int]
    total: NotRequired[int]
