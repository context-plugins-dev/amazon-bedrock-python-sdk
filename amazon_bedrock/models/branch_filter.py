from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BranchFilter(SdkBaseModel):
    name: str
    """The name of the branch to filter by."""

    include_parent_branches: Optional[bool] = Field(default=UNSET, alias="includeParentBranches")
    """Specifies whether to include parent branches in the results. Set to true to include parent branches, or false to
    exclude them."""


class BranchFilterDict(TypedDict):
    name: str
    include_parent_branches: NotRequired[bool]
