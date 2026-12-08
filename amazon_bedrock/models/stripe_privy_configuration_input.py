from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.app_secret_source_stripe_privy_configuration_input import AppSecretSourceStripePrivyConfigurationInputOrStr
from .enums.authorization_private_key_source_stripe_privy_configuration_input import (
    AuthorizationPrivateKeySourceStripePrivyConfigurationInputOrStr,
)
from .secret_reference import SecretReference, SecretReferenceDict


class StripePrivyConfigurationInput(SdkBaseModel):
    app_id: str = Field(alias="appId")
    """The app ID provided by Privy."""

    app_secret: Optional[str] = Field(default=UNSET, alias="appSecret")
    """The app secret provided by Privy."""

    app_secret_source: Optional[AppSecretSourceStripePrivyConfigurationInputOrStr] = Field(
        default=UNSET, alias="appSecretSource"
    )
    """The source type of the app secret. Use MANAGED if the secret is managed by the service, or EXTERNAL if you manage
    the secret yourself in Amazon Web Services Secrets Manager."""

    app_secret_config: Optional[SecretReference] = Field(default=UNSET, alias="appSecretConfig")
    authorization_private_key: Optional[str] = Field(default=UNSET, alias="authorizationPrivateKey")
    """The authorization private key for the Stripe Privy integration."""

    authorization_private_key_source: Optional[AuthorizationPrivateKeySourceStripePrivyConfigurationInputOrStr] = Field(
        default=UNSET, alias="authorizationPrivateKeySource"
    )
    """The source type of the authorization private key. Use MANAGED if the secret is managed by the service, or
    EXTERNAL if you manage the secret yourself in Amazon Web Services Secrets Manager."""

    authorization_private_key_config: Optional[SecretReference] = Field(
        default=UNSET, alias="authorizationPrivateKeyConfig"
    )
    authorization_id: str = Field(alias="authorizationId")
    """The authorization ID for the Stripe Privy integration."""


class StripePrivyConfigurationInputDict(TypedDict):
    app_id: str
    app_secret: NotRequired[str]
    app_secret_source: NotRequired[AppSecretSourceStripePrivyConfigurationInputOrStr]
    app_secret_config: NotRequired[SecretReferenceDict]
    authorization_private_key: NotRequired[str]
    authorization_private_key_source: NotRequired[AuthorizationPrivateKeySourceStripePrivyConfigurationInputOrStr]
    authorization_private_key_config: NotRequired[SecretReferenceDict]
    authorization_id: str
