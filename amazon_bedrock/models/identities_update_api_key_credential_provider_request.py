from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.api_key_secret_source_variant_tuinyo import ApiKeySecretSourceVariantTuinyoOrStr
from .secret_reference import SecretReference, SecretReferenceDict


class IdentitiesUpdateApiKeyCredentialProviderRequest(SdkBaseModel):
    name: str
    """The name of the API key credential provider to update."""

    api_key: Optional[str] = Field(default=UNSET, alias="apiKey")
    """The new API key to use for authentication. This value replaces the existing API key and is encrypted and stored
    securely."""

    api_key_secret_config: Optional[SecretReference] = Field(default=UNSET, alias="apiKeySecretConfig")
    api_key_secret_source: Optional[ApiKeySecretSourceVariantTuinyoOrStr] = Field(
        default=UNSET, alias="apiKeySecretSource"
    )
    """The source type of the API key secret. Use MANAGED if the secret is managed by the service, or EXTERNAL if you
    manage the secret yourself in Amazon Web Services Secrets Manager."""


class IdentitiesUpdateApiKeyCredentialProviderRequestDict(TypedDict):
    name: str
    api_key: NotRequired[str]
    api_key_secret_config: NotRequired[SecretReferenceDict]
    api_key_secret_source: NotRequired[ApiKeySecretSourceVariantTuinyoOrStr]
