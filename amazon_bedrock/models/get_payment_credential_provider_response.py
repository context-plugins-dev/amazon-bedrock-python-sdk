from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.credential_provider_vendor_variant_ikiorh import CredentialProviderVendorVariantIkiorhOrStr
from .payment_provider_configuration_output import (
    PaymentProviderConfigurationOutput,
    PaymentProviderConfigurationOutputDict,
)


class GetPaymentCredentialProviderResponse(SdkBaseModel):
    name: str
    """The name of the payment credential provider."""

    credential_provider_arn: str = Field(alias="credentialProviderArn")
    """The Amazon Resource Name (ARN) of the payment credential provider."""

    credential_provider_vendor: CredentialProviderVendorVariantIkiorhOrStr = Field(alias="credentialProviderVendor")
    """The vendor type for the payment credential provider."""

    provider_configuration_output: PaymentProviderConfigurationOutput = Field(alias="providerConfigurationOutput")
    """Exactly one member is set."""

    created_time: str = Field(alias="createdTime")
    """The timestamp when the payment credential provider was created."""

    last_updated_time: str = Field(alias="lastUpdatedTime")
    """The timestamp when the payment credential provider was last updated."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the payment credential provider."""


class GetPaymentCredentialProviderResponseDict(TypedDict):
    name: str
    credential_provider_arn: str
    credential_provider_vendor: CredentialProviderVendorVariantIkiorhOrStr
    provider_configuration_output: PaymentProviderConfigurationOutputDict
    created_time: str
    last_updated_time: str
    tags: NotRequired[dict[str, str]]
