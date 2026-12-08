from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pattern_object_filter_configuration import PatternObjectFilterConfiguration, PatternObjectFilterConfigurationDict


class CrawlFilterConfiguration(SdkBaseModel):
    type_: Literal["PATTERN"] = Field(default="PATTERN", alias="type")
    """The type of filtering that you want to apply to certain objects or content of the data source. For example, the
    PATTERN type is regular expression patterns you can apply to filter your content."""

    pattern_object_filter: Optional[PatternObjectFilterConfiguration] = Field(
        default=UNSET, alias="patternObjectFilter"
    )


class CrawlFilterConfigurationDict(TypedDict):
    type_: Literal["PATTERN"]
    pattern_object_filter: NotRequired[PatternObjectFilterConfigurationDict]
