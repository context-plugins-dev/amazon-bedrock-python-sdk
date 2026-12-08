from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .redis_enterprise_cloud_field_mapping import RedisEnterpriseCloudFieldMapping, RedisEnterpriseCloudFieldMappingDict


class RedisEnterpriseCloudConfiguration(SdkBaseModel):
    endpoint: str
    """The endpoint URL of the Redis Enterprise Cloud database."""

    vector_index_name: str = Field(alias="vectorIndexName")
    """The name of the vector index."""

    credentials_secret_arn: str = Field(alias="credentialsSecretArn")
    """The Amazon Resource Name (ARN) of the secret that you created in Secrets Manager that is linked to your Redis
    Enterprise Cloud database."""

    field_mapping: RedisEnterpriseCloudFieldMapping = Field(alias="fieldMapping")


class RedisEnterpriseCloudConfigurationDict(TypedDict):
    endpoint: str
    vector_index_name: str
    credentials_secret_arn: str
    field_mapping: RedisEnterpriseCloudFieldMappingDict
