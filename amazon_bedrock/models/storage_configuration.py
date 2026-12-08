from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_storage_configuration import TypeStorageConfigurationOrStr
from .mongo_db_atlas_configuration import MongoDbAtlasConfiguration, MongoDbAtlasConfigurationDict
from .neptune_analytics_configuration import NeptuneAnalyticsConfiguration, NeptuneAnalyticsConfigurationDict
from .open_search_managed_cluster_configuration import (
    OpenSearchManagedClusterConfiguration,
    OpenSearchManagedClusterConfigurationDict,
)
from .open_search_serverless_configuration import (
    OpenSearchServerlessConfiguration,
    OpenSearchServerlessConfigurationDict,
)
from .pinecone_configuration import PineconeConfiguration, PineconeConfigurationDict
from .rds_configuration import RdsConfiguration, RdsConfigurationDict
from .redis_enterprise_cloud_configuration import (
    RedisEnterpriseCloudConfiguration,
    RedisEnterpriseCloudConfigurationDict,
)
from .s3_vectors_configuration import S3VectorsConfiguration, S3VectorsConfigurationDict


class StorageConfiguration(SdkBaseModel):
    type_: TypeStorageConfigurationOrStr = Field(alias="type")
    """The vector store service in which the knowledge base is stored."""

    opensearch_serverless_configuration: Optional[OpenSearchServerlessConfiguration] = Field(
        default=UNSET, alias="opensearchServerlessConfiguration"
    )
    opensearch_managed_cluster_configuration: Optional[OpenSearchManagedClusterConfiguration] = Field(
        default=UNSET, alias="opensearchManagedClusterConfiguration"
    )
    pinecone_configuration: Optional[PineconeConfiguration] = Field(default=UNSET, alias="pineconeConfiguration")
    redis_enterprise_cloud_configuration: Optional[RedisEnterpriseCloudConfiguration] = Field(
        default=UNSET, alias="redisEnterpriseCloudConfiguration"
    )
    rds_configuration: Optional[RdsConfiguration] = Field(default=UNSET, alias="rdsConfiguration")
    mongo_db_atlas_configuration: Optional[MongoDbAtlasConfiguration] = Field(
        default=UNSET, alias="mongoDbAtlasConfiguration"
    )
    neptune_analytics_configuration: Optional[NeptuneAnalyticsConfiguration] = Field(
        default=UNSET, alias="neptuneAnalyticsConfiguration"
    )
    s3_vectors_configuration: Optional[S3VectorsConfiguration] = Field(default=UNSET, alias="s3VectorsConfiguration")


class StorageConfigurationDict(TypedDict):
    type_: TypeStorageConfigurationOrStr
    opensearch_serverless_configuration: NotRequired[OpenSearchServerlessConfigurationDict]
    opensearch_managed_cluster_configuration: NotRequired[OpenSearchManagedClusterConfigurationDict]
    pinecone_configuration: NotRequired[PineconeConfigurationDict]
    redis_enterprise_cloud_configuration: NotRequired[RedisEnterpriseCloudConfigurationDict]
    rds_configuration: NotRequired[RdsConfigurationDict]
    mongo_db_atlas_configuration: NotRequired[MongoDbAtlasConfigurationDict]
    neptune_analytics_configuration: NotRequired[NeptuneAnalyticsConfigurationDict]
    s3_vectors_configuration: NotRequired[S3VectorsConfigurationDict]
