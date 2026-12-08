from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .redshift_provisioned_auth_configuration import (
    RedshiftProvisionedAuthConfiguration,
    RedshiftProvisionedAuthConfigurationDict,
)


class RedshiftProvisionedConfiguration(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The ID of the Amazon Redshift cluster."""

    auth_configuration: RedshiftProvisionedAuthConfiguration = Field(alias="authConfiguration")


class RedshiftProvisionedConfigurationDict(TypedDict):
    cluster_identifier: str
    auth_configuration: RedshiftProvisionedAuthConfigurationDict
