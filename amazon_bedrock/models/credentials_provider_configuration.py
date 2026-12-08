from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_credential_provider_configuration import (
    PaymentCredentialProviderConfiguration,
    PaymentCredentialProviderConfigurationDict,
)


class CredentialsProviderConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    coinbase_cdp: Optional[PaymentCredentialProviderConfiguration] = Field(default=UNSET, alias="coinbaseCDP")
    stripe_privy: Optional[PaymentCredentialProviderConfiguration] = Field(default=UNSET, alias="stripePrivy")


class CredentialsProviderConfigurationDict(TypedDict):
    coinbase_cdp: NotRequired[PaymentCredentialProviderConfigurationDict]
    stripe_privy: NotRequired[PaymentCredentialProviderConfigurationDict]
