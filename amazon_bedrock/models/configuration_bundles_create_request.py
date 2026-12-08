from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_configuration import ComponentConfiguration, ComponentConfigurationDict
from .version_created_by_source import VersionCreatedBySource, VersionCreatedBySourceDict


class ConfigurationBundlesCreateRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    bundle_name: str = Field(alias="bundleName")
    """The name for the configuration bundle. Names must be unique within your account."""

    description: Optional[str] = UNSET
    """The description for the configuration bundle."""

    components: dict[str, ComponentConfiguration]
    """A map of component identifiers to their configurations. Each component represents a configurable element within
    the bundle."""

    branch_name: Optional[str] = Field(default=UNSET, alias="branchName")
    """The branch name for version tracking. Defaults to mainline if not specified."""

    commit_message: Optional[str] = Field(default=UNSET, alias="commitMessage")
    """A commit message describing the initial version of the configuration bundle."""

    created_by: Optional[VersionCreatedBySource] = Field(default=UNSET, alias="createdBy")
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """Optional KMS key ARN for encrypting component configurations."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to the configuration bundle. Tags enable you to categorize your resources
    in different ways, for example, by purpose, owner, or environment."""


class ConfigurationBundlesCreateRequestDict(TypedDict):
    client_token: NotRequired[str]
    bundle_name: str
    description: NotRequired[str]
    components: dict[str, ComponentConfigurationDict]
    branch_name: NotRequired[str]
    commit_message: NotRequired[str]
    created_by: NotRequired[VersionCreatedBySourceDict]
    kms_key_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
