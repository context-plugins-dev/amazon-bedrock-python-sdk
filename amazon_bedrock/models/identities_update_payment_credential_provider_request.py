from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.credential_provider_vendor_variant_jwchpm import CredentialProviderVendorVariantJwchpmOrStr
from .payment_provider_configuration_input import (
    PaymentProviderConfigurationInput,
    PaymentProviderConfigurationInputDict,
)


class IdentitiesUpdatePaymentCredentialProviderRequest(SdkBaseModel):
    name: str
    """The name of the payment credential provider to update."""

    credential_provider_vendor: CredentialProviderVendorVariantJwchpmOrStr = Field(alias="credentialProviderVendor")
    """The vendor type for the payment credential provider (e.g., CoinbaseCDP, StripePrivy)."""

    provider_configuration_input: PaymentProviderConfigurationInput = Field(alias="providerConfigurationInput")
    """Exactly one member is set."""


class IdentitiesUpdatePaymentCredentialProviderRequestDict(TypedDict):
    name: str
    credential_provider_vendor: CredentialProviderVendorVariantJwchpmOrStr
    provider_configuration_input: PaymentProviderConfigurationInputDict
