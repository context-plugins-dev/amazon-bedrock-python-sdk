from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .confluence_crawler_configuration import ConfluenceCrawlerConfiguration, ConfluenceCrawlerConfigurationDict
from .confluence_source_configuration import ConfluenceSourceConfiguration, ConfluenceSourceConfigurationDict


class ConfluenceDataSourceConfiguration(SdkBaseModel):
    source_configuration: ConfluenceSourceConfiguration = Field(alias="sourceConfiguration")
    crawler_configuration: Optional[ConfluenceCrawlerConfiguration] = Field(default=UNSET, alias="crawlerConfiguration")


class ConfluenceDataSourceConfigurationDict(TypedDict):
    source_configuration: ConfluenceSourceConfigurationDict
    crawler_configuration: NotRequired[ConfluenceCrawlerConfigurationDict]
