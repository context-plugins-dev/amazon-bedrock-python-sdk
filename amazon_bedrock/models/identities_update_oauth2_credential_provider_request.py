from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.credential_provider_vendor_google_oauth2 import CredentialProviderVendorGoogleOauth2OrStr
from .oauth2_provider_config_input import Oauth2ProviderConfigInput, Oauth2ProviderConfigInputDict


class IdentitiesUpdateOauth2CredentialProviderRequest(SdkBaseModel):
    name: str
    """The name of the OAuth2 credential provider to update."""

    credential_provider_vendor: CredentialProviderVendorGoogleOauth2OrStr = Field(alias="credentialProviderVendor")
    """The vendor of the OAuth2 credential provider."""

    oauth2_provider_config_input: Oauth2ProviderConfigInput = Field(alias="oauth2ProviderConfigInput")
    """Exactly one member is set."""


class IdentitiesUpdateOauth2CredentialProviderRequestDict(TypedDict):
    name: str
    credential_provider_vendor: CredentialProviderVendorGoogleOauth2OrStr
    oauth2_provider_config_input: Oauth2ProviderConfigInputDict
