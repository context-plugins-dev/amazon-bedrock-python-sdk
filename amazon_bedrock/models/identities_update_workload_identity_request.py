from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdentitiesUpdateWorkloadIdentityRequest(SdkBaseModel):
    name: str
    """The name of the workload identity to update."""

    allowed_resource_oauth2_return_urls: Optional[list[str]] = Field(
        default=UNSET, alias="allowedResourceOauth2ReturnUrls"
    )
    """The new list of allowed OAuth2 return URLs for resources associated with this workload identity. This list
    replaces the existing list."""


class IdentitiesUpdateWorkloadIdentityRequestDict(TypedDict):
    name: str
    allowed_resource_oauth2_return_urls: NotRequired[list[str]]
