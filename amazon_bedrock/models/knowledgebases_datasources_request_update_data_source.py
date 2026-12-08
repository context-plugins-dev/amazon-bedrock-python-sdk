from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_configuration import DataSourceConfiguration, DataSourceConfigurationDict
from .enums.data_deletion_policy_knowledgebases_datasources_request_update_data_source import (
    DataDeletionPolicyKnowledgebasesDatasourcesRequestUpdateDataSourceOrStr,
)
from .server_side_encryption_configuration import (
    ServerSideEncryptionConfiguration,
    ServerSideEncryptionConfigurationDict,
)
from .vector_ingestion_configuration import VectorIngestionConfiguration, VectorIngestionConfigurationDict


class KnowledgebasesDatasourcesRequestUpdateDataSource(SdkBaseModel):
    name: str
    """Specifies a new name for the data source."""

    description: Optional[str] = UNSET
    """Specifies a new description for the data source."""

    data_source_configuration: DataSourceConfiguration = Field(alias="dataSourceConfiguration")
    data_deletion_policy: Optional[DataDeletionPolicyKnowledgebasesDatasourcesRequestUpdateDataSourceOrStr] = Field(
        default=UNSET, alias="dataDeletionPolicy"
    )
    """The data deletion policy for the data source that you want to update."""

    server_side_encryption_configuration: Optional[ServerSideEncryptionConfiguration] = Field(
        default=UNSET, alias="serverSideEncryptionConfiguration"
    )
    vector_ingestion_configuration: Optional[VectorIngestionConfiguration] = Field(
        default=UNSET, alias="vectorIngestionConfiguration"
    )


class KnowledgebasesDatasourcesRequestUpdateDataSourceDict(TypedDict):
    name: str
    description: NotRequired[str]
    data_source_configuration: DataSourceConfigurationDict
    data_deletion_policy: NotRequired[DataDeletionPolicyKnowledgebasesDatasourcesRequestUpdateDataSourceOrStr]
    server_side_encryption_configuration: NotRequired[ServerSideEncryptionConfigurationDict]
    vector_ingestion_configuration: NotRequired[VectorIngestionConfigurationDict]
