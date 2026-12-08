from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_redshift_query_engine_storage_configuration import TypeRedshiftQueryEngineStorageConfigurationOrStr
from .redshift_query_engine_aws_data_catalog_storage_configuration import (
    RedshiftQueryEngineAwsDataCatalogStorageConfiguration,
    RedshiftQueryEngineAwsDataCatalogStorageConfigurationDict,
)
from .redshift_query_engine_redshift_storage_configuration import (
    RedshiftQueryEngineRedshiftStorageConfiguration,
    RedshiftQueryEngineRedshiftStorageConfigurationDict,
)


class RedshiftQueryEngineStorageConfiguration(SdkBaseModel):
    type_: TypeRedshiftQueryEngineStorageConfigurationOrStr = Field(alias="type")
    """The data storage service to use."""

    aws_data_catalog_configuration: Optional[RedshiftQueryEngineAwsDataCatalogStorageConfiguration] = Field(
        default=UNSET, alias="awsDataCatalogConfiguration"
    )
    redshift_configuration: Optional[RedshiftQueryEngineRedshiftStorageConfiguration] = Field(
        default=UNSET, alias="redshiftConfiguration"
    )


class RedshiftQueryEngineStorageConfigurationDict(TypedDict):
    type_: TypeRedshiftQueryEngineStorageConfigurationOrStr
    aws_data_catalog_configuration: NotRequired[RedshiftQueryEngineAwsDataCatalogStorageConfigurationDict]
    redshift_configuration: NotRequired[RedshiftQueryEngineRedshiftStorageConfigurationDict]
