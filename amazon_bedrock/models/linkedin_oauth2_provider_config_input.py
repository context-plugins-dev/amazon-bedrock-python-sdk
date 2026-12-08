from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.client_secret_source_variant_nfmcou import ClientSecretSourceVariantNfmcouOrStr
from .secret_reference import SecretReference, SecretReferenceDict


class LinkedinOauth2ProviderConfigInput(SdkBaseModel):
    client_id: str = Field(alias="clientId")
    """The client ID for the LinkedIn OAuth2 provider. This identifier is assigned by LinkedIn when you register your
    application."""

    client_secret: Optional[str] = Field(default=UNSET, alias="clientSecret")
    """The client secret for the LinkedIn OAuth2 provider. This secret is assigned by LinkedIn and used along with the
    client ID to authenticate your application."""

    client_secret_config: Optional[SecretReference] = Field(default=UNSET, alias="clientSecretConfig")
    client_secret_source: Optional[ClientSecretSourceVariantNfmcouOrStr] = Field(
        default=UNSET, alias="clientSecretSource"
    )
    """The source type of the client secret. Use MANAGED if the secret is managed by the service, or EXTERNAL if you
    manage the secret yourself in Amazon Web Services Secrets Manager."""


class LinkedinOauth2ProviderConfigInputDict(TypedDict):
    client_id: str
    client_secret: NotRequired[str]
    client_secret_config: NotRequired[SecretReferenceDict]
    client_secret_source: NotRequired[ClientSecretSourceVariantNfmcouOrStr]
