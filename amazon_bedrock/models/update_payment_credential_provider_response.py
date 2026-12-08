from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.credential_provider_vendor_update_payment_credential_provider_response import (
    CredentialProviderVendorUpdatePaymentCredentialProviderResponseOrStr,
)
from .payment_provider_configuration_output import (
    PaymentProviderConfigurationOutput,
    PaymentProviderConfigurationOutputDict,
)


class UpdatePaymentCredentialProviderResponse(SdkBaseModel):
    name: str
    """The name of the updated payment credential provider."""

    credential_provider_vendor: CredentialProviderVendorUpdatePaymentCredentialProviderResponseOrStr = Field(
        alias="credentialProviderVendor"
    )
    """The vendor type for the updated payment credential provider."""

    credential_provider_arn: str = Field(alias="credentialProviderArn")
    """The Amazon Resource Name (ARN) of the updated payment credential provider."""

    provider_configuration_output: PaymentProviderConfigurationOutput = Field(alias="providerConfigurationOutput")
    """Exactly one member is set."""

    created_time: str = Field(alias="createdTime")
    """The timestamp when the payment credential provider was created."""

    last_updated_time: str = Field(alias="lastUpdatedTime")
    """The timestamp when the payment credential provider was last updated."""


class UpdatePaymentCredentialProviderResponseDict(TypedDict):
    name: str
    credential_provider_vendor: CredentialProviderVendorUpdatePaymentCredentialProviderResponseOrStr
    credential_provider_arn: str
    provider_configuration_output: PaymentProviderConfigurationOutputDict
    created_time: str
    last_updated_time: str
