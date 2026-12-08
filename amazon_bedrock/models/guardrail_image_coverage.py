from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailImageCoverage(SdkBaseModel):
    guarded: Optional[int] = UNSET
    """The count (integer) of images guardrails guarded."""

    total: Optional[int] = UNSET
    """Represents the total number of images (integer) that were in the request (guarded and unguarded)."""


class GuardrailImageCoverageDict(TypedDict):
    guarded: NotRequired[int]
    total: NotRequired[int]
