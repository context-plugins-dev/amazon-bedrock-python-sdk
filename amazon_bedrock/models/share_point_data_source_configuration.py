from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .share_point_crawler_configuration import SharePointCrawlerConfiguration, SharePointCrawlerConfigurationDict
from .share_point_source_configuration import SharePointSourceConfiguration, SharePointSourceConfigurationDict


class SharePointDataSourceConfiguration(SdkBaseModel):
    source_configuration: SharePointSourceConfiguration = Field(alias="sourceConfiguration")
    crawler_configuration: Optional[SharePointCrawlerConfiguration] = Field(default=UNSET, alias="crawlerConfiguration")


class SharePointDataSourceConfigurationDict(TypedDict):
    source_configuration: SharePointSourceConfigurationDict
    crawler_configuration: NotRequired[SharePointCrawlerConfigurationDict]
