from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_type import TargetTypeOrStr


class SessionFinding(SdkBaseModel):
    target_id: Optional[str] = Field(default=UNSET, alias="targetId")
    """The identifier or name of the location in the session where the failure was found, interpreted according to
    targetType."""

    target_type: Optional[TargetTypeOrStr] = Field(default=UNSET, alias="targetType")
    """The type of location that targetId refers to."""

    description: str
    """A description of the failure."""

    category: Optional[str] = UNSET
    """The category of the failure."""

    confidence: Optional[float] = UNSET
    """The confidence that the finding is a failure, from 0 to 1."""


class SessionFindingDict(TypedDict):
    target_id: NotRequired[str]
    target_type: NotRequired[TargetTypeOrStr]
    description: str
    category: NotRequired[str]
    confidence: NotRequired[float]
