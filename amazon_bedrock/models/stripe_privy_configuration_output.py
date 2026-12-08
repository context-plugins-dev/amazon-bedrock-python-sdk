from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.app_secret_source import AppSecretSourceOrStr
from .enums.authorization_private_key_source import AuthorizationPrivateKeySourceOrStr
from .secret import Secret, SecretDict


class StripePrivyConfigurationOutput(SdkBaseModel):
    app_id: str = Field(alias="appId")
    """The app ID provided by Privy."""

    app_secret_arn: Secret = Field(alias="appSecretArn")
    app_secret_json_key: Optional[str] = Field(default=UNSET, alias="appSecretJsonKey")
    """The JSON key used to extract the app secret value from the Amazon Web Services Secrets Manager secret."""

    app_secret_source: Optional[AppSecretSourceOrStr] = Field(default=UNSET, alias="appSecretSource")
    """The source type of the app secret. Either MANAGED if the secret is managed by the service, or EXTERNAL if managed
    by the user in Amazon Web Services Secrets Manager."""

    authorization_private_key_arn: Secret = Field(alias="authorizationPrivateKeyArn")
    authorization_private_key_json_key: Optional[str] = Field(default=UNSET, alias="authorizationPrivateKeyJsonKey")
    """The JSON key used to extract the authorization private key value from the Amazon Web Services Secrets Manager
    secret."""

    authorization_private_key_source: Optional[AuthorizationPrivateKeySourceOrStr] = Field(
        default=UNSET, alias="authorizationPrivateKeySource"
    )
    """The source type of the authorization private key. Either MANAGED if the secret is managed by the service, or
    EXTERNAL if managed by the user in Amazon Web Services Secrets Manager."""

    authorization_id: str = Field(alias="authorizationId")
    """The authorization ID for the Stripe Privy integration."""


class StripePrivyConfigurationOutputDict(TypedDict):
    app_id: str
    app_secret_arn: SecretDict
    app_secret_json_key: NotRequired[str]
    app_secret_source: NotRequired[AppSecretSourceOrStr]
    authorization_private_key_arn: SecretDict
    authorization_private_key_json_key: NotRequired[str]
    authorization_private_key_source: NotRequired[AuthorizationPrivateKeySourceOrStr]
    authorization_id: str
