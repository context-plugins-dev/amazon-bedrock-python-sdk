from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inline_ground_truth import InlineGroundTruth, InlineGroundTruthDict


class GroundTruthSource(SdkBaseModel):
    """Exactly one member is set."""

    inline: Optional[InlineGroundTruth] = UNSET


class GroundTruthSourceDict(TypedDict):
    inline: NotRequired[InlineGroundTruthDict]
