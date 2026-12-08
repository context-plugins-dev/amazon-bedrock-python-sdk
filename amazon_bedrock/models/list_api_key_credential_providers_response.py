from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_key_credential_provider_item import ApiKeyCredentialProviderItem, ApiKeyCredentialProviderItemDict


class ListApiKeyCredentialProvidersResponse(SdkBaseModel):
    credential_providers: list[ApiKeyCredentialProviderItem] = Field(alias="credentialProviders")
    """The list of API key credential providers."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token for the next page of results."""


class ListApiKeyCredentialProvidersResponseDict(TypedDict):
    credential_providers: list[ApiKeyCredentialProviderItemDict]
    next_token: NotRequired[str]
