from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.credential_provider_vendor_variant_jwchpm import CredentialProviderVendorVariantJwchpmOrStr
from .payment_provider_configuration_input import (
    PaymentProviderConfigurationInput,
    PaymentProviderConfigurationInputDict,
)


class IdentitiesCreatePaymentCredentialProviderRequest(SdkBaseModel):
    name: str
    """Unique name for the payment credential provider."""

    credential_provider_vendor: CredentialProviderVendorVariantJwchpmOrStr = Field(alias="credentialProviderVendor")
    """The vendor type for the payment credential provider (e.g., CoinbaseCDP, StripePrivy)."""

    provider_configuration_input: PaymentProviderConfigurationInput = Field(alias="providerConfigurationInput")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """Optional tags for resource organization."""


class IdentitiesCreatePaymentCredentialProviderRequestDict(TypedDict):
    name: str
    credential_provider_vendor: CredentialProviderVendorVariantJwchpmOrStr
    provider_configuration_input: PaymentProviderConfigurationInputDict
    tags: NotRequired[dict[str, str]]
