from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_configuration import ComponentConfiguration, ComponentConfigurationDict
from .version_lineage_metadata import VersionLineageMetadata, VersionLineageMetadataDict


class GetConfigurationBundleVersionResponse(SdkBaseModel):
    bundle_arn: str = Field(alias="bundleArn")
    """The Amazon Resource Name (ARN) of the configuration bundle."""

    bundle_id: str = Field(alias="bundleId")
    """The unique identifier of the configuration bundle."""

    bundle_name: str = Field(alias="bundleName")
    """The name of the configuration bundle."""

    description: Optional[str] = UNSET
    """The description of the configuration bundle."""

    version_id: str = Field(alias="versionId")
    """The version identifier of this configuration bundle version."""

    components: dict[str, ComponentConfiguration]
    """A map of component identifiers to their configurations for this version."""

    lineage_metadata: Optional[VersionLineageMetadata] = Field(default=UNSET, alias="lineageMetadata")
    created_at: str = Field(alias="createdAt")
    """The timestamp when the configuration bundle was created."""

    version_created_at: str = Field(alias="versionCreatedAt")
    """The timestamp when this specific version was created."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """KMS key ARN used to encrypt component configurations, if CMK was provided."""


class GetConfigurationBundleVersionResponseDict(TypedDict):
    bundle_arn: str
    bundle_id: str
    bundle_name: str
    description: NotRequired[str]
    version_id: str
    components: dict[str, ComponentConfigurationDict]
    lineage_metadata: NotRequired[VersionLineageMetadataDict]
    created_at: str
    version_created_at: str
    kms_key_arn: NotRequired[str]
