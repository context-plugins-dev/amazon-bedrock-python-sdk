from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.api_key_secret_source import ApiKeySecretSourceOrStr
from .enums.wallet_secret_source import WalletSecretSourceOrStr
from .secret_reference import SecretReference, SecretReferenceDict


class CoinbaseCdpConfigurationInput(SdkBaseModel):
    api_key_id: str = Field(alias="apiKeyId")
    """The API key identifier provided by Coinbase Developer Platform."""

    api_key_secret: Optional[str] = Field(default=UNSET, alias="apiKeySecret")
    """The API key secret provided by Coinbase Developer Platform."""

    api_key_secret_source: Optional[ApiKeySecretSourceOrStr] = Field(default=UNSET, alias="apiKeySecretSource")
    """The source type of the API key secret for the Coinbase Developer Platform. Use MANAGED if the secret is managed
    by the service, or EXTERNAL if you manage the secret yourself in Amazon Web Services Secrets Manager."""

    api_key_secret_config: Optional[SecretReference] = Field(default=UNSET, alias="apiKeySecretConfig")
    wallet_secret: Optional[str] = Field(default=UNSET, alias="walletSecret")
    """The wallet secret provided by Coinbase Developer Platform."""

    wallet_secret_source: Optional[WalletSecretSourceOrStr] = Field(default=UNSET, alias="walletSecretSource")
    """The source type of the wallet secret for the Coinbase Developer Platform. Use MANAGED if the secret is managed by
    the service, or EXTERNAL if you manage the secret yourself in Amazon Web Services Secrets Manager."""

    wallet_secret_config: Optional[SecretReference] = Field(default=UNSET, alias="walletSecretConfig")


class CoinbaseCdpConfigurationInputDict(TypedDict):
    api_key_id: str
    api_key_secret: NotRequired[str]
    api_key_secret_source: NotRequired[ApiKeySecretSourceOrStr]
    api_key_secret_config: NotRequired[SecretReferenceDict]
    wallet_secret: NotRequired[str]
    wallet_secret_source: NotRequired[WalletSecretSourceOrStr]
    wallet_secret_config: NotRequired[SecretReferenceDict]
