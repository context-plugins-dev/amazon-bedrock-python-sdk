from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationContent(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The text content of the ground truth data. Used for expected response text and assertion statements."""


class EvaluationContentDict(TypedDict):
    text: NotRequired[str]
