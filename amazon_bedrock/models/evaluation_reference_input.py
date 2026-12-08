from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .context import Context, ContextDict
from .evaluation_content import EvaluationContent, EvaluationContentDict
from .evaluation_expected_trajectory import EvaluationExpectedTrajectory, EvaluationExpectedTrajectoryDict


class EvaluationReferenceInput(SdkBaseModel):
    context: Context
    """Exactly one member is set."""

    expected_response: Optional[EvaluationContent] = Field(default=UNSET, alias="expectedResponse")
    """Exactly one member is set."""

    assertions: Optional[list[EvaluationContent]] = UNSET
    """A list of assertion statements for session-level evaluation. Each assertion describes an expected behavior or
    outcome the agent should demonstrate during the session."""

    expected_trajectory: Optional[EvaluationExpectedTrajectory] = Field(default=UNSET, alias="expectedTrajectory")


class EvaluationReferenceInputDict(TypedDict):
    context: ContextDict
    expected_response: NotRequired[EvaluationContentDict]
    assertions: NotRequired[list[EvaluationContentDict]]
    expected_trajectory: NotRequired[EvaluationExpectedTrajectoryDict]
