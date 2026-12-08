from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .salesforce_crawler_configuration import SalesforceCrawlerConfiguration, SalesforceCrawlerConfigurationDict
from .salesforce_source_configuration import SalesforceSourceConfiguration, SalesforceSourceConfigurationDict


class SalesforceDataSourceConfiguration(SdkBaseModel):
    source_configuration: SalesforceSourceConfiguration = Field(alias="sourceConfiguration")
    crawler_configuration: Optional[SalesforceCrawlerConfiguration] = Field(default=UNSET, alias="crawlerConfiguration")


class SalesforceDataSourceConfigurationDict(TypedDict):
    source_configuration: SalesforceSourceConfigurationDict
    crawler_configuration: NotRequired[SalesforceCrawlerConfigurationDict]
