from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroundTruthTurnInput(SdkBaseModel):
    """Exactly one member is set."""

    prompt: Optional[str] = UNSET
    """The text prompt for this conversation turn."""


class GroundTruthTurnInputDict(TypedDict):
    prompt: NotRequired[str]
