from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SamplingConfig(SdkBaseModel):
    sampling_percentage: float = Field(alias="samplingPercentage")
    """The percentage of agent traces to sample for evaluation, ranging from 0.01% to 100%."""


class SamplingConfigDict(TypedDict):
    sampling_percentage: float
