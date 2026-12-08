from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateConfigurationBundleResponse(SdkBaseModel):
    bundle_arn: str = Field(alias="bundleArn")
    """The Amazon Resource Name (ARN) of the updated configuration bundle."""

    bundle_id: str = Field(alias="bundleId")
    """The unique identifier of the updated configuration bundle."""

    version_id: str = Field(alias="versionId")
    """The new version identifier created by this update."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the configuration bundle was updated."""


class UpdateConfigurationBundleResponseDict(TypedDict):
    bundle_arn: str
    bundle_id: str
    version_id: str
    updated_at: str
