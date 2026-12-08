from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.client_secret_source_variant_efvoxq import ClientSecretSourceVariantEfvoxqOrStr
from .enums.status_createfailed import StatusCreatefailedOrStr
from .oauth2_provider_config_output import Oauth2ProviderConfigOutput, Oauth2ProviderConfigOutputDict
from .secret import Secret, SecretDict


class CreateOauth2CredentialProviderResponse(SdkBaseModel):
    client_secret_arn: Secret = Field(alias="clientSecretArn")
    client_secret_json_key: Optional[str] = Field(default=UNSET, alias="clientSecretJsonKey")
    """The JSON key used to extract the client secret value from the Amazon Web Services Secrets Manager secret."""

    client_secret_source: Optional[ClientSecretSourceVariantEfvoxqOrStr] = Field(
        default=UNSET, alias="clientSecretSource"
    )
    """The source type of the client secret. Either MANAGED if the secret is managed by the service, or EXTERNAL if
    managed by the user in Amazon Web Services Secrets Manager."""

    name: str
    """The name of the OAuth2 credential provider."""

    credential_provider_arn: str = Field(alias="credentialProviderArn")
    """The Amazon Resource Name (ARN) of the OAuth2 credential provider."""

    callback_url: Optional[str] = Field(default=UNSET, alias="callbackUrl")
    """Callback URL to register on the OAuth2 credential provider as an allowed callback URL. This URL is where the
    OAuth2 authorization server redirects users after they complete the authorization flow."""

    oauth2_provider_config_output: Optional[Oauth2ProviderConfigOutput] = Field(
        default=UNSET, alias="oauth2ProviderConfigOutput"
    )
    """Exactly one member is set."""

    status: Optional[StatusCreatefailedOrStr] = UNSET
    """The current status of the OAuth2 credential provider."""


class CreateOauth2CredentialProviderResponseDict(TypedDict):
    client_secret_arn: SecretDict
    client_secret_json_key: NotRequired[str]
    client_secret_source: NotRequired[ClientSecretSourceVariantEfvoxqOrStr]
    name: str
    credential_provider_arn: str
    callback_url: NotRequired[str]
    oauth2_provider_config_output: NotRequired[Oauth2ProviderConfigOutputDict]
    status: NotRequired[StatusCreatefailedOrStr]
