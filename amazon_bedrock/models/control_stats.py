from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ControlStats(SdkBaseModel):
    variant_name: str = Field(alias="variantName")
    """The name of the control variant."""

    sample_size: int = Field(alias="sampleSize")
    """The number of sessions evaluated for the control variant."""

    mean: float
    """The mean evaluation score for the control variant."""


class ControlStatsDict(TypedDict):
    variant_name: str
    sample_size: int
    mean: float
