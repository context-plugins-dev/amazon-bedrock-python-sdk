from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Branch(SdkBaseModel):
    root_event_id: Optional[str] = Field(default=UNSET, alias="rootEventId")
    """The identifier of the root event for this branch."""

    name: str
    """The name of the branch."""


class BranchDict(TypedDict):
    root_event_id: NotRequired[str]
    name: str
