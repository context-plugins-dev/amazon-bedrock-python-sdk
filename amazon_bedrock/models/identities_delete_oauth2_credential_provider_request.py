from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesDeleteOauth2CredentialProviderRequest(SdkBaseModel):
    name: str
    """The name of the OAuth2 credential provider to delete."""


class IdentitiesDeleteOauth2CredentialProviderRequestDict(TypedDict):
    name: str
