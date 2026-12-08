from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeStorageConfiguration(str, Enum):
    """The vector store service in which the knowledge base is stored."""

    OPENSEARCH_SERVERLESS = "OPENSEARCH_SERVERLESS"
    PINECONE = "PINECONE"
    REDIS_ENTERPRISE_CLOUD = "REDIS_ENTERPRISE_CLOUD"
    RDS = "RDS"
    MONGO_DB_ATLAS = "MONGO_DB_ATLAS"
    NEPTUNE_ANALYTICS = "NEPTUNE_ANALYTICS"
    OPENSEARCH_MANAGED_CLUSTER = "OPENSEARCH_MANAGED_CLUSTER"
    S3_VECTORS = "S3_VECTORS"

    __str__ = str.__str__


TypeStorageConfigurationOrStr: TypeAlias = Annotated[
    TypeStorageConfiguration | str, open_enum_validator(TypeStorageConfiguration)
]
