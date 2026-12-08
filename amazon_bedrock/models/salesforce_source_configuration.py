from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SalesforceSourceConfiguration(SdkBaseModel):
    host_url: str = Field(alias="hostUrl")
    """The Salesforce host URL or instance URL."""

    auth_type: Literal["OAUTH2_CLIENT_CREDENTIALS"] = Field(default="OAUTH2_CLIENT_CREDENTIALS", alias="authType")
    """The supported authentication type to authenticate and connect to your Salesforce instance."""

    credentials_secret_arn: str = Field(alias="credentialsSecretArn")
    """The Amazon Resource Name of an Secrets Manager secret that stores your authentication credentials for your
    Salesforce instance URL. For more information on the key-value pairs that must be included in your secret, depending
    on your authentication type, see Salesforce connection configuration."""


class SalesforceSourceConfigurationDict(TypedDict):
    host_url: str
    auth_type: Literal["OAUTH2_CLIENT_CREDENTIALS"]
    credentials_secret_arn: str
