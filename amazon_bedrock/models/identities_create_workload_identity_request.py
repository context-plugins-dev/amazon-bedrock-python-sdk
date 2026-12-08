from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdentitiesCreateWorkloadIdentityRequest(SdkBaseModel):
    name: str
    """The name of the workload identity. The name must be unique within your account."""

    allowed_resource_oauth2_return_urls: Optional[list[str]] = Field(
        default=UNSET, alias="allowedResourceOauth2ReturnUrls"
    )
    """The list of allowed OAuth2 return URLs for resources associated with this workload identity."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to the workload identity. Tags enable you to categorize your resources in
    different ways, for example, by purpose, owner, or environment."""


class IdentitiesCreateWorkloadIdentityRequestDict(TypedDict):
    name: str
    allowed_resource_oauth2_return_urls: NotRequired[list[str]]
    tags: NotRequired[dict[str, str]]
