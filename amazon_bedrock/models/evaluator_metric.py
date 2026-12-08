from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .control_stats import ControlStats, ControlStatsDict
from .variant_result import VariantResult, VariantResultDict


class EvaluatorMetric(SdkBaseModel):
    evaluator_arn: str = Field(alias="evaluatorArn")
    """The Amazon Resource Name (ARN) of the evaluator."""

    control_stats: ControlStats = Field(alias="controlStats")
    variant_results: list[VariantResult] = Field(alias="variantResults")
    """The results for each treatment variant compared against the control."""


class EvaluatorMetricDict(TypedDict):
    evaluator_arn: str
    control_stats: ControlStatsDict
    variant_results: list[VariantResultDict]
