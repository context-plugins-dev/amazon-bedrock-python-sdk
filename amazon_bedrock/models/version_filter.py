from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VersionFilter(SdkBaseModel):
    branch_name: Optional[str] = Field(default=UNSET, alias="branchName")
    """Filter by branch name."""

    created_by_name: Optional[str] = Field(default=UNSET, alias="createdByName")
    """Filter by creation source name."""

    latest_per_branch: Optional[bool] = Field(default=UNSET, alias="latestPerBranch")
    """When true, returns only the latest version for each branch. When false or not specified, returns all versions.
    Can be combined with branchName to get the latest version for a specific branch."""


class VersionFilterDict(TypedDict):
    branch_name: NotRequired[str]
    created_by_name: NotRequired[str]
    latest_per_branch: NotRequired[bool]
