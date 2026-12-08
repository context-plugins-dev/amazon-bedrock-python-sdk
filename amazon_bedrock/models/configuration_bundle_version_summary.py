from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .version_lineage_metadata import VersionLineageMetadata, VersionLineageMetadataDict


class ConfigurationBundleVersionSummary(SdkBaseModel):
    bundle_arn: str = Field(alias="bundleArn")
    """The Amazon Resource Name (ARN) of the configuration bundle."""

    bundle_id: str = Field(alias="bundleId")
    """The unique identifier of the configuration bundle."""

    version_id: str = Field(alias="versionId")
    """The version identifier of this configuration bundle version."""

    lineage_metadata: Optional[VersionLineageMetadata] = Field(default=UNSET, alias="lineageMetadata")
    version_created_at: str = Field(alias="versionCreatedAt")
    """The timestamp when this version was created."""


class ConfigurationBundleVersionSummaryDict(TypedDict):
    bundle_arn: str
    bundle_id: str
    version_id: str
    lineage_metadata: NotRequired[VersionLineageMetadataDict]
    version_created_at: str
