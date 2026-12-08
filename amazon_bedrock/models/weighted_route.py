from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .target_traffic_split_entry import TargetTrafficSplitEntry, TargetTrafficSplitEntryDict


class WeightedRoute(SdkBaseModel):
    traffic_split: list[TargetTrafficSplitEntry] = Field(alias="trafficSplit")
    """The traffic split entries defining how traffic is distributed between targets."""


class WeightedRouteDict(TypedDict):
    traffic_split: list[TargetTrafficSplitEntryDict]
