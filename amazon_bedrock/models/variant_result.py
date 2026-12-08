from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .confidence_interval import ConfidenceInterval, ConfidenceIntervalDict


class VariantResult(SdkBaseModel):
    variant_name: str = Field(alias="variantName")
    """The name of the treatment variant."""

    sample_size: int = Field(alias="sampleSize")
    """The number of sessions evaluated for this variant."""

    mean: float
    """The mean evaluation score for this variant."""

    absolute_change: Optional[float] = Field(default=UNSET, alias="absoluteChange")
    """The absolute change in mean score compared to the control variant."""

    percent_change: Optional[float] = Field(default=UNSET, alias="percentChange")
    """The percentage change in mean score compared to the control variant."""

    p_value: Optional[float] = Field(default=UNSET, alias="pValue")
    """The p-value indicating the statistical significance of the observed difference."""

    confidence_interval: Optional[ConfidenceInterval] = Field(default=UNSET, alias="confidenceInterval")
    is_significant: bool = Field(alias="isSignificant")
    """Whether the observed difference is statistically significant."""


class VariantResultDict(TypedDict):
    variant_name: str
    sample_size: int
    mean: float
    absolute_change: NotRequired[float]
    percent_change: NotRequired[float]
    p_value: NotRequired[float]
    confidence_interval: NotRequired[ConfidenceIntervalDict]
    is_significant: bool
