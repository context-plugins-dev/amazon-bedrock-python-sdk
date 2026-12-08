from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.credential_provider_vendor_identities_create_oauth2_credential_provider_request import (
    CredentialProviderVendorIdentitiesCreateOauth2CredentialProviderRequestOrStr,
)
from .oauth2_provider_config_input import Oauth2ProviderConfigInput, Oauth2ProviderConfigInputDict


class IdentitiesCreateOauth2CredentialProviderRequest(SdkBaseModel):
    name: str
    """The name of the OAuth2 credential provider. The name must be unique within your account."""

    credential_provider_vendor: CredentialProviderVendorIdentitiesCreateOauth2CredentialProviderRequestOrStr = Field(
        alias="credentialProviderVendor"
    )
    """The vendor of the OAuth2 credential provider. This specifies which OAuth2 implementation to use."""

    oauth2_provider_config_input: Oauth2ProviderConfigInput = Field(alias="oauth2ProviderConfigInput")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to the OAuth2 credential provider. Tags enable you to categorize your
    resources in different ways, for example, by purpose, owner, or environment."""


class IdentitiesCreateOauth2CredentialProviderRequestDict(TypedDict):
    name: str
    credential_provider_vendor: CredentialProviderVendorIdentitiesCreateOauth2CredentialProviderRequestOrStr
    oauth2_provider_config_input: Oauth2ProviderConfigInputDict
    tags: NotRequired[dict[str, str]]
