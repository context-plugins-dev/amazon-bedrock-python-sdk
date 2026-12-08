from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.frequency import FrequencyOrStr


class ClusteringConfig(SdkBaseModel):
    frequencies: list[FrequencyOrStr]
    """The list of frequencies at which clustering batch evaluations are triggered."""


class ClusteringConfigDict(TypedDict):
    frequencies: list[FrequencyOrStr]
