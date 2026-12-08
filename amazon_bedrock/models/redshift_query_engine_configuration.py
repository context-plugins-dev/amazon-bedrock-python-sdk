from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_redshift_query_engine_configuration import TypeRedshiftQueryEngineConfigurationOrStr
from .redshift_provisioned_configuration import RedshiftProvisionedConfiguration, RedshiftProvisionedConfigurationDict
from .redshift_serverless_configuration import RedshiftServerlessConfiguration, RedshiftServerlessConfigurationDict


class RedshiftQueryEngineConfiguration(SdkBaseModel):
    type_: TypeRedshiftQueryEngineConfigurationOrStr = Field(alias="type")
    """The type of query engine."""

    serverless_configuration: Optional[RedshiftServerlessConfiguration] = Field(
        default=UNSET, alias="serverlessConfiguration"
    )
    provisioned_configuration: Optional[RedshiftProvisionedConfiguration] = Field(
        default=UNSET, alias="provisionedConfiguration"
    )


class RedshiftQueryEngineConfigurationDict(TypedDict):
    type_: TypeRedshiftQueryEngineConfigurationOrStr
    serverless_configuration: NotRequired[RedshiftServerlessConfigurationDict]
    provisioned_configuration: NotRequired[RedshiftProvisionedConfigurationDict]
