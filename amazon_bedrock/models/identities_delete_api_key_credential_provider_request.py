from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesDeleteApiKeyCredentialProviderRequest(SdkBaseModel):
    name: str
    """The name of the API key credential provider to delete."""


class IdentitiesDeleteApiKeyCredentialProviderRequestDict(TypedDict):
    name: str
