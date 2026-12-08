from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdentitiesListOauth2CredentialProvidersRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of results to return."""


class IdentitiesListOauth2CredentialProvidersRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
