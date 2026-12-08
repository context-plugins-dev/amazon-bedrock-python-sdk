from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_configuration import ComponentConfiguration, ComponentConfigurationDict
from .version_created_by_source import VersionCreatedBySource, VersionCreatedBySourceDict


class ConfigurationBundlesRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    bundle_name: Optional[str] = Field(default=UNSET, alias="bundleName")
    """The updated name for the configuration bundle."""

    description: Optional[str] = UNSET
    """The updated description for the configuration bundle."""

    components: Optional[dict[str, ComponentConfiguration]] = UNSET
    """The updated component configurations. Creates a new version of the bundle."""

    parent_version_ids: list[str] = Field(alias="parentVersionIds")
    """A list of parent version identifiers for lineage tracking. Regular commits have a single parent. Merge commits
    have two parents: the target branch parent and the source branch parent. If the branch already exists, the first
    parent must be the latest version on that branch."""

    branch_name: Optional[str] = Field(default=UNSET, alias="branchName")
    """The branch name for this version. If not specified, inherits the parent's branch or defaults to mainline."""

    commit_message: str = Field(alias="commitMessage")
    """A commit message describing the changes in this version."""

    created_by: Optional[VersionCreatedBySource] = Field(default=UNSET, alias="createdBy")
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """Optional KMS key ARN for encrypting component configurations. If provided, components will be encrypted with this
    key. If the bundle already has a KMS key, this rotates to the new key."""


class ConfigurationBundlesRequestDict(TypedDict):
    client_token: NotRequired[str]
    bundle_name: NotRequired[str]
    description: NotRequired[str]
    components: NotRequired[dict[str, ComponentConfigurationDict]]
    parent_version_ids: list[str]
    branch_name: NotRequired[str]
    commit_message: str
    created_by: NotRequired[VersionCreatedBySourceDict]
    kms_key_arn: NotRequired[str]
