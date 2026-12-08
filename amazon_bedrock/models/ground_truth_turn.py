from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_content import EvaluationContent, EvaluationContentDict
from .ground_truth_turn_input import GroundTruthTurnInput, GroundTruthTurnInputDict


class GroundTruthTurn(SdkBaseModel):
    input: Optional[GroundTruthTurnInput] = UNSET
    """Exactly one member is set."""

    expected_response: Optional[EvaluationContent] = Field(default=UNSET, alias="expectedResponse")
    """Exactly one member is set."""


class GroundTruthTurnDict(TypedDict):
    input: NotRequired[GroundTruthTurnInputDict]
    expected_response: NotRequired[EvaluationContentDict]
