from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.api_key_secret_source_variant_tbooux import ApiKeySecretSourceVariantTboouxOrStr
from .enums.wallet_secret_source_coinbase_cdp_configuration_output import (
    WalletSecretSourceCoinbaseCdpConfigurationOutputOrStr,
)
from .secret import Secret, SecretDict


class CoinbaseCdpConfigurationOutput(SdkBaseModel):
    api_key_id: str = Field(alias="apiKeyId")
    """The API key identifier provided by Coinbase Developer Platform."""

    api_key_secret_arn: Secret = Field(alias="apiKeySecretArn")
    api_key_secret_json_key: Optional[str] = Field(default=UNSET, alias="apiKeySecretJsonKey")
    """The JSON key used to extract the API key secret value from the Amazon Web Services Secrets Manager secret."""

    api_key_secret_source: Optional[ApiKeySecretSourceVariantTboouxOrStr] = Field(
        default=UNSET, alias="apiKeySecretSource"
    )
    """The source type of the API key secret. Either MANAGED if the secret is managed by the service, or EXTERNAL if
    managed by the user in Amazon Web Services Secrets Manager."""

    wallet_secret_arn: Secret = Field(alias="walletSecretArn")
    wallet_secret_json_key: Optional[str] = Field(default=UNSET, alias="walletSecretJsonKey")
    """The JSON key used to extract the wallet secret value from the Amazon Web Services Secrets Manager secret."""

    wallet_secret_source: Optional[WalletSecretSourceCoinbaseCdpConfigurationOutputOrStr] = Field(
        default=UNSET, alias="walletSecretSource"
    )
    """The source type of the wallet secret. Either MANAGED if the secret is managed by the service, or EXTERNAL if
    managed by the user in Amazon Web Services Secrets Manager."""


class CoinbaseCdpConfigurationOutputDict(TypedDict):
    api_key_id: str
    api_key_secret_arn: SecretDict
    api_key_secret_json_key: NotRequired[str]
    api_key_secret_source: NotRequired[ApiKeySecretSourceVariantTboouxOrStr]
    wallet_secret_arn: SecretDict
    wallet_secret_json_key: NotRequired[str]
    wallet_secret_source: NotRequired[WalletSecretSourceCoinbaseCdpConfigurationOutputOrStr]
