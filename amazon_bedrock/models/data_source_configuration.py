from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .confluence_data_source_configuration import (
    ConfluenceDataSourceConfiguration,
    ConfluenceDataSourceConfigurationDict,
)
from .enums.type_amazon_bedrock_data_sources_api import TypeAmazonBedrockDataSourcesApiOrStr
from .managed_knowledge_base_connector_configuration import (
    ManagedKnowledgeBaseConnectorConfiguration,
    ManagedKnowledgeBaseConnectorConfigurationDict,
)
from .s3_data_source_configuration import S3DataSourceConfiguration, S3DataSourceConfigurationDict
from .salesforce_data_source_configuration import (
    SalesforceDataSourceConfiguration,
    SalesforceDataSourceConfigurationDict,
)
from .share_point_data_source_configuration import (
    SharePointDataSourceConfiguration,
    SharePointDataSourceConfigurationDict,
)
from .web_data_source_configuration import WebDataSourceConfiguration, WebDataSourceConfigurationDict


class DataSourceConfiguration(SdkBaseModel):
    type_: TypeAmazonBedrockDataSourcesApiOrStr = Field(alias="type")
    """The type of data source."""

    managed_knowledge_base_connector_configuration: Optional[ManagedKnowledgeBaseConnectorConfiguration] = Field(
        default=UNSET, alias="managedKnowledgeBaseConnectorConfiguration"
    )
    s3_configuration: Optional[S3DataSourceConfiguration] = Field(default=UNSET, alias="s3Configuration")
    web_configuration: Optional[WebDataSourceConfiguration] = Field(default=UNSET, alias="webConfiguration")
    confluence_configuration: Optional[ConfluenceDataSourceConfiguration] = Field(
        default=UNSET, alias="confluenceConfiguration"
    )
    salesforce_configuration: Optional[SalesforceDataSourceConfiguration] = Field(
        default=UNSET, alias="salesforceConfiguration"
    )
    share_point_configuration: Optional[SharePointDataSourceConfiguration] = Field(
        default=UNSET, alias="sharePointConfiguration"
    )


class DataSourceConfigurationDict(TypedDict):
    type_: TypeAmazonBedrockDataSourcesApiOrStr
    managed_knowledge_base_connector_configuration: NotRequired[ManagedKnowledgeBaseConnectorConfigurationDict]
    s3_configuration: NotRequired[S3DataSourceConfigurationDict]
    web_configuration: NotRequired[WebDataSourceConfigurationDict]
    confluence_configuration: NotRequired[ConfluenceDataSourceConfigurationDict]
    salesforce_configuration: NotRequired[SalesforceDataSourceConfigurationDict]
    share_point_configuration: NotRequired[SharePointDataSourceConfigurationDict]
