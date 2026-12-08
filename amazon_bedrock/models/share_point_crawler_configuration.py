from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .crawl_filter_configuration import CrawlFilterConfiguration, CrawlFilterConfigurationDict


class SharePointCrawlerConfiguration(SdkBaseModel):
    filter_configuration: Optional[CrawlFilterConfiguration] = Field(default=UNSET, alias="filterConfiguration")


class SharePointCrawlerConfigurationDict(TypedDict):
    filter_configuration: NotRequired[CrawlFilterConfigurationDict]
