from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .oauth2_credential_provider_item import Oauth2CredentialProviderItem, Oauth2CredentialProviderItemDict


class ListOauth2CredentialProvidersResponse(SdkBaseModel):
    credential_providers: list[Oauth2CredentialProviderItem] = Field(alias="credentialProviders")
    """The list of OAuth2 credential providers."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token for the next page of results."""


class ListOauth2CredentialProvidersResponseDict(TypedDict):
    credential_providers: list[Oauth2CredentialProviderItemDict]
    next_token: NotRequired[str]
