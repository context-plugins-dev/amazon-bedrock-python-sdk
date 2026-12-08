from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_redshift_serverless_auth_configuration import TypeRedshiftServerlessAuthConfigurationOrStr


class RedshiftServerlessAuthConfiguration(SdkBaseModel):
    type_: TypeRedshiftServerlessAuthConfigurationOrStr = Field(alias="type")
    """The type of authentication to use."""

    username_password_secret_arn: Optional[str] = Field(default=UNSET, alias="usernamePasswordSecretArn")
    """The ARN of an Secrets Manager secret for authentication."""


class RedshiftServerlessAuthConfigurationDict(TypedDict):
    type_: TypeRedshiftServerlessAuthConfigurationOrStr
    username_password_secret_arn: NotRequired[str]
