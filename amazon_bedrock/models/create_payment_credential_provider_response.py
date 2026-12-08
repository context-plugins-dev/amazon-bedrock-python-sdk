from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.credential_provider_vendor import CredentialProviderVendorOrStr
from .payment_provider_configuration_output import (
    PaymentProviderConfigurationOutput,
    PaymentProviderConfigurationOutputDict,
)


class CreatePaymentCredentialProviderResponse(SdkBaseModel):
    name: str
    """The name of the created payment credential provider."""

    credential_provider_vendor: CredentialProviderVendorOrStr = Field(alias="credentialProviderVendor")
    """The vendor type for the created payment credential provider."""

    credential_provider_arn: str = Field(alias="credentialProviderArn")
    """The Amazon Resource Name (ARN) of the created payment credential provider."""

    provider_configuration_output: PaymentProviderConfigurationOutput = Field(alias="providerConfigurationOutput")
    """Exactly one member is set."""


class CreatePaymentCredentialProviderResponseDict(TypedDict):
    name: str
    credential_provider_vendor: CredentialProviderVendorOrStr
    credential_provider_arn: str
    provider_configuration_output: PaymentProviderConfigurationOutputDict
