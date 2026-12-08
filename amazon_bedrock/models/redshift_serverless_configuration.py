from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .redshift_serverless_auth_configuration import (
    RedshiftServerlessAuthConfiguration,
    RedshiftServerlessAuthConfigurationDict,
)


class RedshiftServerlessConfiguration(SdkBaseModel):
    workgroup_arn: str = Field(alias="workgroupArn")
    """The ARN of the Amazon Redshift workgroup."""

    auth_configuration: RedshiftServerlessAuthConfiguration = Field(alias="authConfiguration")


class RedshiftServerlessConfigurationDict(TypedDict):
    workgroup_arn: str
    auth_configuration: RedshiftServerlessAuthConfigurationDict
