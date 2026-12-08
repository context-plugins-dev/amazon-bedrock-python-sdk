from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_variant_xlduss import StatusVariantXldussOrStr


class CreateBrowserProfileResponse(SdkBaseModel):
    profile_id: str = Field(alias="profileId")
    """The unique identifier of the created browser profile."""

    profile_arn: str = Field(alias="profileArn")
    """The Amazon Resource Name (ARN) of the created browser profile."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the browser profile was created."""

    status: StatusVariantXldussOrStr
    """The current status of the browser profile."""


class CreateBrowserProfileResponseDict(TypedDict):
    profile_id: str
    profile_arn: str
    created_at: RFC3339DateTime
    status: StatusVariantXldussOrStr
