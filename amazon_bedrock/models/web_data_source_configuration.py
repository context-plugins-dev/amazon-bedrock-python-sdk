from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .web_crawler_configuration import WebCrawlerConfiguration, WebCrawlerConfigurationDict
from .web_source_configuration import WebSourceConfiguration, WebSourceConfigurationDict


class WebDataSourceConfiguration(SdkBaseModel):
    source_configuration: WebSourceConfiguration = Field(alias="sourceConfiguration")
    crawler_configuration: Optional[WebCrawlerConfiguration] = Field(default=UNSET, alias="crawlerConfiguration")


class WebDataSourceConfigurationDict(TypedDict):
    source_configuration: WebSourceConfigurationDict
    crawler_configuration: NotRequired[WebCrawlerConfigurationDict]
