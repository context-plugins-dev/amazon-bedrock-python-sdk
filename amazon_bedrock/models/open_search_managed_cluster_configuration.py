from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .open_search_managed_cluster_field_mapping import (
    OpenSearchManagedClusterFieldMapping,
    OpenSearchManagedClusterFieldMappingDict,
)


class OpenSearchManagedClusterConfiguration(SdkBaseModel):
    domain_endpoint: str = Field(alias="domainEndpoint")
    """The endpoint URL the OpenSearch domain."""

    domain_arn: str = Field(alias="domainArn")
    """The Amazon Resource Name (ARN) of the OpenSearch domain."""

    vector_index_name: str = Field(alias="vectorIndexName")
    """The name of the vector store."""

    field_mapping: OpenSearchManagedClusterFieldMapping = Field(alias="fieldMapping")


class OpenSearchManagedClusterConfigurationDict(TypedDict):
    domain_endpoint: str
    domain_arn: str
    vector_index_name: str
    field_mapping: OpenSearchManagedClusterFieldMappingDict
