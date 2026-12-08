from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .version_created_by_source import VersionCreatedBySource, VersionCreatedBySourceDict


class VersionLineageMetadata(SdkBaseModel):
    parent_version_ids: Optional[list[str]] = Field(default=UNSET, alias="parentVersionIds")
    """A list of parent version identifiers. Regular commits have 0-1 parents. Merge commits have 2 parents: the target
    branch parent and the source branch parent. The first parent represents the primary lineage."""

    branch_name: Optional[str] = Field(default=UNSET, alias="branchName")
    """The branch name for this version. If not specified, inherits the parent's branch or defaults to mainline."""

    created_by: Optional[VersionCreatedBySource] = Field(default=UNSET, alias="createdBy")
    commit_message: Optional[str] = Field(default=UNSET, alias="commitMessage")
    """A commit message describing the changes in this version."""


class VersionLineageMetadataDict(TypedDict):
    parent_version_ids: NotRequired[list[str]]
    branch_name: NotRequired[str]
    created_by: NotRequired[VersionCreatedBySourceDict]
    commit_message: NotRequired[str]
