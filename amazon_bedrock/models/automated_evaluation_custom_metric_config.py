from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_evaluation_custom_metric_source import (
    AutomatedEvaluationCustomMetricSource,
    AutomatedEvaluationCustomMetricSourceDict,
)
from .custom_metric_evaluator_model_config import CustomMetricEvaluatorModelConfig, CustomMetricEvaluatorModelConfigDict


class AutomatedEvaluationCustomMetricConfig(SdkBaseModel):
    custom_metrics: list[AutomatedEvaluationCustomMetricSource] = Field(alias="customMetrics")
    """Defines a list of custom metrics to be used in an Amazon Bedrock evaluation job."""

    evaluator_model_config: CustomMetricEvaluatorModelConfig = Field(alias="evaluatorModelConfig")


class AutomatedEvaluationCustomMetricConfigDict(TypedDict):
    custom_metrics: list[AutomatedEvaluationCustomMetricSourceDict]
    evaluator_model_config: CustomMetricEvaluatorModelConfigDict
