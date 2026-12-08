from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .traffic_split_entry import TrafficSplitEntry, TrafficSplitEntryDict


class WeightedOverride(SdkBaseModel):
    traffic_split: list[TrafficSplitEntry] = Field(alias="trafficSplit")
    """The traffic split entries defining how traffic is distributed between configuration bundle versions."""


class WeightedOverrideDict(TypedDict):
    traffic_split: list[TrafficSplitEntryDict]
