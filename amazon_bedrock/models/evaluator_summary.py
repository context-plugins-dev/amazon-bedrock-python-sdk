from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluator_statistics import EvaluatorStatistics, EvaluatorStatisticsDict


class EvaluatorSummary(SdkBaseModel):
    evaluator_id: Optional[str] = Field(default=UNSET, alias="evaluatorId")
    """The unique identifier of the evaluator."""

    evaluation_dimension_name: Optional[str] = Field(default=UNSET, alias="evaluationDimensionName")
    """The name of the dimension that this summary covers. This field is set only for evaluators that use a
    multi-dimensional rating scale, where each dimension is summarized separately. For single-scale evaluators, this
    field is not set."""

    statistics: Optional[EvaluatorStatistics] = UNSET
    total_evaluated: Optional[int] = Field(default=UNSET, alias="totalEvaluated")
    """The total number of sessions evaluated by this evaluator."""

    total_failed: Optional[int] = Field(default=UNSET, alias="totalFailed")
    """The total number of sessions that failed evaluation by this evaluator."""


class EvaluatorSummaryDict(TypedDict):
    evaluator_id: NotRequired[str]
    evaluation_dimension_name: NotRequired[str]
    statistics: NotRequired[EvaluatorStatisticsDict]
    total_evaluated: NotRequired[int]
    total_failed: NotRequired[int]
