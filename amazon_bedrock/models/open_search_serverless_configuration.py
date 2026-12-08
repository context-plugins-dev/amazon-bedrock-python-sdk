from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .open_search_serverless_field_mapping import OpenSearchServerlessFieldMapping, OpenSearchServerlessFieldMappingDict


class OpenSearchServerlessConfiguration(SdkBaseModel):
    collection_arn: str = Field(alias="collectionArn")
    """The Amazon Resource Name (ARN) of the OpenSearch Service vector store."""

    vector_index_name: str = Field(alias="vectorIndexName")
    """The name of the vector store."""

    field_mapping: OpenSearchServerlessFieldMapping = Field(alias="fieldMapping")


class OpenSearchServerlessConfigurationDict(TypedDict):
    collection_arn: str
    vector_index_name: str
    field_mapping: OpenSearchServerlessFieldMappingDict
