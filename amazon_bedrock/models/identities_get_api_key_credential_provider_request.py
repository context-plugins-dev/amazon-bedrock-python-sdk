from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesGetApiKeyCredentialProviderRequest(SdkBaseModel):
    name: str
    """The name of the API key credential provider to retrieve."""


class IdentitiesGetApiKeyCredentialProviderRequestDict(TypedDict):
    name: str
