from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.api_key_secret_source_variant_tbooux import ApiKeySecretSourceVariantTboouxOrStr
from .secret import Secret, SecretDict


class UpdateApiKeyCredentialProviderResponse(SdkBaseModel):
    api_key_secret_arn: Secret = Field(alias="apiKeySecretArn")
    api_key_secret_json_key: Optional[str] = Field(default=UNSET, alias="apiKeySecretJsonKey")
    """The JSON key used to extract the API key value from the Amazon Web Services Secrets Manager secret."""

    api_key_secret_source: Optional[ApiKeySecretSourceVariantTboouxOrStr] = Field(
        default=UNSET, alias="apiKeySecretSource"
    )
    """The source type of the API key secret. Either MANAGED if the secret is managed by the service, or EXTERNAL if
    managed by the user in Amazon Web Services Secrets Manager."""

    name: str
    """The name of the API key credential provider."""

    credential_provider_arn: str = Field(alias="credentialProviderArn")
    """The Amazon Resource Name (ARN) of the API key credential provider."""

    created_time: str = Field(alias="createdTime")
    """The timestamp when the API key credential provider was created."""

    last_updated_time: str = Field(alias="lastUpdatedTime")
    """The timestamp when the API key credential provider was last updated."""


class UpdateApiKeyCredentialProviderResponseDict(TypedDict):
    api_key_secret_arn: SecretDict
    api_key_secret_json_key: NotRequired[str]
    api_key_secret_source: NotRequired[ApiKeySecretSourceVariantTboouxOrStr]
    name: str
    credential_provider_arn: str
    created_time: str
    last_updated_time: str
