from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfidenceInterval(SdkBaseModel):
    lower: Optional[float] = UNSET
    """The lower bound of the confidence interval."""

    upper: Optional[float] = UNSET
    """The upper bound of the confidence interval."""


class ConfidenceIntervalDict(TypedDict):
    lower: NotRequired[float]
    upper: NotRequired[float]
