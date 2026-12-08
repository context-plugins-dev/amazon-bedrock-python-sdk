from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_configuration import DataSourceConfiguration, DataSourceConfigurationDict
from .enums.data_deletion_policy_knowledgebases_datasources_request import (
    DataDeletionPolicyKnowledgebasesDatasourcesRequestOrStr,
)
from .server_side_encryption_configuration import (
    ServerSideEncryptionConfiguration,
    ServerSideEncryptionConfigurationDict,
)
from .vector_ingestion_configuration import VectorIngestionConfiguration, VectorIngestionConfigurationDict


class KnowledgebasesDatasourcesRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    name: str
    """The name of the data source."""

    description: Optional[str] = UNSET
    """A description of the data source."""

    data_source_configuration: DataSourceConfiguration = Field(alias="dataSourceConfiguration")
    data_deletion_policy: Optional[DataDeletionPolicyKnowledgebasesDatasourcesRequestOrStr] = Field(
        default=UNSET, alias="dataDeletionPolicy"
    )
    """The data deletion policy for the data source. You can set the data deletion policy to: DELETE: Deletes all data
    from your data source that’s converted into vector embeddings upon deletion of a knowledge base or data source
    resource. Note that the vector store itself is not deleted, only the data. This flag is ignored if an Amazon Web
    Services account is deleted. RETAIN: Retains all data from your data source that’s converted into vector embeddings
    upon deletion of a knowledge base or data source resource. Note that the vector store itself is not deleted if you
    delete a knowledge base or data s"""

    server_side_encryption_configuration: Optional[ServerSideEncryptionConfiguration] = Field(
        default=UNSET, alias="serverSideEncryptionConfiguration"
    )
    vector_ingestion_configuration: Optional[VectorIngestionConfiguration] = Field(
        default=UNSET, alias="vectorIngestionConfiguration"
    )


class KnowledgebasesDatasourcesRequestDict(TypedDict):
    client_token: NotRequired[str]
    name: str
    description: NotRequired[str]
    data_source_configuration: DataSourceConfigurationDict
    data_deletion_policy: NotRequired[DataDeletionPolicyKnowledgebasesDatasourcesRequestOrStr]
    server_side_encryption_configuration: NotRequired[ServerSideEncryptionConfigurationDict]
    vector_ingestion_configuration: NotRequired[VectorIngestionConfigurationDict]
