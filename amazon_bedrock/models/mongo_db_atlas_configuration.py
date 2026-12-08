from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mongo_db_atlas_field_mapping import MongoDbAtlasFieldMapping, MongoDbAtlasFieldMappingDict


class MongoDbAtlasConfiguration(SdkBaseModel):
    endpoint: str
    """The endpoint URL of your MongoDB Atlas cluster for your knowledge base."""

    database_name: str = Field(alias="databaseName")
    """The database name in your MongoDB Atlas cluster for your knowledge base."""

    collection_name: str = Field(alias="collectionName")
    """The collection name of the knowledge base in MongoDB Atlas."""

    vector_index_name: str = Field(alias="vectorIndexName")
    """The name of the MongoDB Atlas vector search index."""

    credentials_secret_arn: str = Field(alias="credentialsSecretArn")
    """The Amazon Resource Name (ARN) of the secret that you created in Secrets Manager that contains user credentials
    for your MongoDB Atlas cluster."""

    field_mapping: MongoDbAtlasFieldMapping = Field(alias="fieldMapping")
    endpoint_service_name: Optional[str] = Field(default=UNSET, alias="endpointServiceName")
    """The name of the VPC endpoint service in your account that is connected to your MongoDB Atlas cluster."""

    text_index_name: Optional[str] = Field(default=UNSET, alias="textIndexName")
    """The name of the text search index in the MongoDB collection. This is required for using the hybrid search
    feature."""


class MongoDbAtlasConfigurationDict(TypedDict):
    endpoint: str
    database_name: str
    collection_name: str
    vector_index_name: str
    credentials_secret_arn: str
    field_mapping: MongoDbAtlasFieldMappingDict
    endpoint_service_name: NotRequired[str]
    text_index_name: NotRequired[str]
