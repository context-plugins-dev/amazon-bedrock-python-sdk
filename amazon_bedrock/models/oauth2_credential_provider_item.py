from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.credential_provider_vendor_google_oauth2 import CredentialProviderVendorGoogleOauth2OrStr


class Oauth2CredentialProviderItem(SdkBaseModel):
    name: str
    """The name of the OAuth2 credential provider."""

    credential_provider_vendor: CredentialProviderVendorGoogleOauth2OrStr = Field(alias="credentialProviderVendor")
    """The vendor of the OAuth2 credential provider."""

    credential_provider_arn: str = Field(alias="credentialProviderArn")
    """The Amazon Resource Name (ARN) of the OAuth2 credential provider."""

    created_time: str = Field(alias="createdTime")
    """The timestamp when the OAuth2 credential provider was created."""

    last_updated_time: str = Field(alias="lastUpdatedTime")
    """The timestamp when the OAuth2 credential provider was last updated."""


class Oauth2CredentialProviderItemDict(TypedDict):
    name: str
    credential_provider_vendor: CredentialProviderVendorGoogleOauth2OrStr
    credential_provider_arn: str
    created_time: str
    last_updated_time: str
