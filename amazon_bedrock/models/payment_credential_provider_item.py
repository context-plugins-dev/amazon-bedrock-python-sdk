from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.credential_provider_vendor_variant_ikiorh import CredentialProviderVendorVariantIkiorhOrStr


class PaymentCredentialProviderItem(SdkBaseModel):
    name: str
    """The name of the payment credential provider."""

    credential_provider_vendor: CredentialProviderVendorVariantIkiorhOrStr = Field(alias="credentialProviderVendor")
    """The vendor type for the payment credential provider."""

    credential_provider_arn: str = Field(alias="credentialProviderArn")
    """The Amazon Resource Name (ARN) of the payment credential provider."""

    created_time: str = Field(alias="createdTime")
    """The timestamp when the payment credential provider was created."""

    last_updated_time: str = Field(alias="lastUpdatedTime")
    """The timestamp when the payment credential provider was last updated."""


class PaymentCredentialProviderItemDict(TypedDict):
    name: str
    credential_provider_vendor: CredentialProviderVendorVariantIkiorhOrStr
    credential_provider_arn: str
    created_time: str
    last_updated_time: str
