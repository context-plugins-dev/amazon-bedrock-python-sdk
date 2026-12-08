from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pattern_object_filter import PatternObjectFilter, PatternObjectFilterDict


class PatternObjectFilterConfiguration(SdkBaseModel):
    filters: list[PatternObjectFilter]
    """The configuration of specific filters applied to your data source content. You can filter out or include certain
    content."""


class PatternObjectFilterConfigurationDict(TypedDict):
    filters: list[PatternObjectFilterDict]
