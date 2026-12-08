from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.auth_type import AuthTypeOrStr


class ConfluenceSourceConfiguration(SdkBaseModel):
    host_url: str = Field(alias="hostUrl")
    """The Confluence host URL or instance URL."""

    host_type: Literal["SAAS"] = Field(default="SAAS", alias="hostType")
    """The supported host type, whether online/cloud or server/on-premises."""

    auth_type: AuthTypeOrStr = Field(alias="authType")
    """The supported authentication type to authenticate and connect to your Confluence instance."""

    credentials_secret_arn: str = Field(alias="credentialsSecretArn")
    """The Amazon Resource Name of an Secrets Manager secret that stores your authentication credentials for your
    Confluence instance URL. For more information on the key-value pairs that must be included in your secret, depending
    on your authentication type, see Confluence connection configuration."""


class ConfluenceSourceConfigurationDict(TypedDict):
    host_url: str
    host_type: Literal["SAAS"]
    auth_type: AuthTypeOrStr
    credentials_secret_arn: str
