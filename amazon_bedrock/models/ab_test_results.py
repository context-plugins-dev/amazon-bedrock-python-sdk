from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluator_metric import EvaluatorMetric, EvaluatorMetricDict


class AbTestResults(SdkBaseModel):
    analysis_timestamp: Optional[str] = Field(default=UNSET, alias="analysisTimestamp")
    """The timestamp when the analysis was performed."""

    evaluator_metrics: list[EvaluatorMetric] = Field(alias="evaluatorMetrics")
    """The per-evaluator metrics comparing control and treatment variants."""


class AbTestResultsDict(TypedDict):
    analysis_timestamp: NotRequired[str]
    evaluator_metrics: list[EvaluatorMetricDict]
