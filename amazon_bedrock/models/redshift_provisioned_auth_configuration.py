from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_redshift_provisioned_auth_configuration import TypeRedshiftProvisionedAuthConfigurationOrStr


class RedshiftProvisionedAuthConfiguration(SdkBaseModel):
    type_: TypeRedshiftProvisionedAuthConfigurationOrStr = Field(alias="type")
    """The type of authentication to use."""

    database_user: Optional[str] = Field(default=UNSET, alias="databaseUser")
    """The database username for authentication to an Amazon Redshift provisioned data warehouse."""

    username_password_secret_arn: Optional[str] = Field(default=UNSET, alias="usernamePasswordSecretArn")
    """The ARN of an Secrets Manager secret for authentication."""


class RedshiftProvisionedAuthConfigurationDict(TypedDict):
    type_: TypeRedshiftProvisionedAuthConfigurationOrStr
    database_user: NotRequired[str]
    username_password_secret_arn: NotRequired[str]
