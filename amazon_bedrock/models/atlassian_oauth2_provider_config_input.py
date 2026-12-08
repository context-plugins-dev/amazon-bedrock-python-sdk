from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.client_secret_source import ClientSecretSourceOrStr
from .secret_reference import SecretReference, SecretReferenceDict


class AtlassianOauth2ProviderConfigInput(SdkBaseModel):
    client_id: str = Field(alias="clientId")
    """The client ID for the Atlassian OAuth2 provider. This identifier is assigned by Atlassian when you register your
    application."""

    client_secret: Optional[str] = Field(default=UNSET, alias="clientSecret")
    """The client secret for the Atlassian OAuth2 provider. This secret is assigned by Atlassian and used along with the
    client ID to authenticate your application."""

    client_secret_config: Optional[SecretReference] = Field(default=UNSET, alias="clientSecretConfig")
    client_secret_source: Optional[ClientSecretSourceOrStr] = Field(default=UNSET, alias="clientSecretSource")
    """The source type of the client secret for the Atlassian OAuth2 provider. Use MANAGED if the secret is managed by
    the service, or EXTERNAL if you manage the secret yourself in Amazon Web Services Secrets Manager."""


class AtlassianOauth2ProviderConfigInputDict(TypedDict):
    client_id: str
    client_secret: NotRequired[str]
    client_secret_config: NotRequired[SecretReferenceDict]
    client_secret_source: NotRequired[ClientSecretSourceOrStr]
