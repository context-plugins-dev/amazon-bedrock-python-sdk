from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateConfigurationBundleResponse(SdkBaseModel):
    bundle_arn: str = Field(alias="bundleArn")
    """The Amazon Resource Name (ARN) of the created configuration bundle."""

    bundle_id: str = Field(alias="bundleId")
    """The unique identifier of the created configuration bundle."""

    version_id: str = Field(alias="versionId")
    """The initial version identifier of the configuration bundle."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the configuration bundle was created."""


class CreateConfigurationBundleResponseDict(TypedDict):
    bundle_arn: str
    bundle_id: str
    version_id: str
    created_at: str
