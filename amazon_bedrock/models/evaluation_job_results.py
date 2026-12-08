from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluator_summary import EvaluatorSummary, EvaluatorSummaryDict


class EvaluationJobResults(SdkBaseModel):
    number_of_sessions_completed: Optional[int] = Field(default=UNSET, alias="numberOfSessionsCompleted")
    """The number of sessions that have been successfully evaluated."""

    number_of_sessions_in_progress: Optional[int] = Field(default=UNSET, alias="numberOfSessionsInProgress")
    """The number of sessions currently being evaluated."""

    number_of_sessions_failed: Optional[int] = Field(default=UNSET, alias="numberOfSessionsFailed")
    """The number of sessions that failed evaluation."""

    total_number_of_sessions: Optional[int] = Field(default=UNSET, alias="totalNumberOfSessions")
    """The total number of sessions included in the batch evaluation."""

    number_of_sessions_ignored: Optional[int] = Field(default=UNSET, alias="numberOfSessionsIgnored")
    """The number of sessions that were ignored during evaluation."""

    evaluator_summaries: Optional[list[EvaluatorSummary]] = Field(default=UNSET, alias="evaluatorSummaries")
    """A list of per-evaluator summary statistics."""


class EvaluationJobResultsDict(TypedDict):
    number_of_sessions_completed: NotRequired[int]
    number_of_sessions_in_progress: NotRequired[int]
    number_of_sessions_failed: NotRequired[int]
    total_number_of_sessions: NotRequired[int]
    number_of_sessions_ignored: NotRequired[int]
    evaluator_summaries: NotRequired[list[EvaluatorSummaryDict]]
