from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_generation_configuration import QueryGenerationConfiguration, QueryGenerationConfigurationDict
from .redshift_query_engine_configuration import RedshiftQueryEngineConfiguration, RedshiftQueryEngineConfigurationDict
from .redshift_query_engine_storage_configuration import (
    RedshiftQueryEngineStorageConfiguration,
    RedshiftQueryEngineStorageConfigurationDict,
)


class RedshiftConfiguration(SdkBaseModel):
    storage_configurations: list[RedshiftQueryEngineStorageConfiguration] = Field(alias="storageConfigurations")
    """Specifies configurations for Amazon Redshift database storage."""

    query_engine_configuration: RedshiftQueryEngineConfiguration = Field(alias="queryEngineConfiguration")
    query_generation_configuration: Optional[QueryGenerationConfiguration] = Field(
        default=UNSET, alias="queryGenerationConfiguration"
    )


class RedshiftConfigurationDict(TypedDict):
    storage_configurations: list[RedshiftQueryEngineStorageConfigurationDict]
    query_engine_configuration: RedshiftQueryEngineConfigurationDict
    query_generation_configuration: NotRequired[QueryGenerationConfigurationDict]
