from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_content import EvaluationContent, EvaluationContentDict
from .evaluation_expected_trajectory import EvaluationExpectedTrajectory, EvaluationExpectedTrajectoryDict
from .ground_truth_turn import GroundTruthTurn, GroundTruthTurnDict


class InlineGroundTruth(SdkBaseModel):
    assertions: Optional[list[EvaluationContent]] = UNSET
    """Assertions for evaluation, reuses common model EvaluationContentList."""

    expected_trajectory: Optional[EvaluationExpectedTrajectory] = Field(default=UNSET, alias="expectedTrajectory")
    turns: Optional[list[GroundTruthTurn]] = UNSET
    """A list of per-turn ground truth data, each containing an input prompt and expected response."""


class InlineGroundTruthDict(TypedDict):
    assertions: NotRequired[list[EvaluationContentDict]]
    expected_trajectory: NotRequired[EvaluationExpectedTrajectoryDict]
    turns: NotRequired[list[GroundTruthTurnDict]]
