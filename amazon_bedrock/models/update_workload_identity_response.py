from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateWorkloadIdentityResponse(SdkBaseModel):
    name: str
    """The name of the workload identity."""

    workload_identity_arn: str = Field(alias="workloadIdentityArn")
    """The Amazon Resource Name (ARN) of the workload identity."""

    allowed_resource_oauth2_return_urls: Optional[list[str]] = Field(
        default=UNSET, alias="allowedResourceOauth2ReturnUrls"
    )
    """The list of allowed OAuth2 return URLs for resources associated with this workload identity."""

    created_time: str = Field(alias="createdTime")
    """The timestamp when the workload identity was created."""

    last_updated_time: str = Field(alias="lastUpdatedTime")
    """The timestamp when the workload identity was last updated."""


class UpdateWorkloadIdentityResponseDict(TypedDict):
    name: str
    workload_identity_arn: str
    allowed_resource_oauth2_return_urls: NotRequired[list[str]]
    created_time: str
    last_updated_time: str
