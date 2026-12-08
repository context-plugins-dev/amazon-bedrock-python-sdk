from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_source_configuration import DataSourceConfiguration, DataSourceConfigurationDict
from .enums.data_deletion_policy import DataDeletionPolicyOrStr
from .enums.status_amazon_bedrock_data_sources_api import StatusAmazonBedrockDataSourcesApiOrStr
from .server_side_encryption_configuration import (
    ServerSideEncryptionConfiguration,
    ServerSideEncryptionConfigurationDict,
)
from .vector_ingestion_configuration import VectorIngestionConfiguration, VectorIngestionConfigurationDict


class DataSource(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base to which the data source belongs."""

    data_source_id: str = Field(alias="dataSourceId")
    """The unique identifier of the data source."""

    name: str
    """The name of the data source."""

    status: StatusAmazonBedrockDataSourcesApiOrStr
    """The status of the data source. The following statuses are possible: Available – The data source has been created
    and is ready for ingestion into the knowledge base. Deleting – The data source is being deleted."""

    description: Optional[str] = UNSET
    """The description of the data source."""

    data_source_configuration: DataSourceConfiguration = Field(alias="dataSourceConfiguration")
    server_side_encryption_configuration: Optional[ServerSideEncryptionConfiguration] = Field(
        default=UNSET, alias="serverSideEncryptionConfiguration"
    )
    vector_ingestion_configuration: Optional[VectorIngestionConfiguration] = Field(
        default=UNSET, alias="vectorIngestionConfiguration"
    )
    data_deletion_policy: Optional[DataDeletionPolicyOrStr] = Field(default=UNSET, alias="dataDeletionPolicy")
    """The data deletion policy for the data source."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the data source was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the data source was last updated."""

    failure_reasons: Optional[list[str]] = Field(default=UNSET, alias="failureReasons")
    """The detailed reasons on the failure to delete a data source."""


class DataSourceDict(TypedDict):
    knowledge_base_id: str
    data_source_id: str
    name: str
    status: StatusAmazonBedrockDataSourcesApiOrStr
    description: NotRequired[str]
    data_source_configuration: DataSourceConfigurationDict
    server_side_encryption_configuration: NotRequired[ServerSideEncryptionConfigurationDict]
    vector_ingestion_configuration: NotRequired[VectorIngestionConfigurationDict]
    data_deletion_policy: NotRequired[DataDeletionPolicyOrStr]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    failure_reasons: NotRequired[list[str]]
