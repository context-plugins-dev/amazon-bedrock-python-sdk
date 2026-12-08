from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_evaluation_custom_metric_config import (
    AutomatedEvaluationCustomMetricConfig,
    AutomatedEvaluationCustomMetricConfigDict,
)
from .evaluation_dataset_metric_config import EvaluationDatasetMetricConfig, EvaluationDatasetMetricConfigDict
from .evaluator_model_config import EvaluatorModelConfig, EvaluatorModelConfigDict


class AutomatedEvaluationConfig(SdkBaseModel):
    dataset_metric_configs: list[EvaluationDatasetMetricConfig] = Field(alias="datasetMetricConfigs")
    """Configuration details of the prompt datasets and metrics you want to use for your evaluation job."""

    evaluator_model_config: Optional[EvaluatorModelConfig] = Field(default=UNSET, alias="evaluatorModelConfig")
    """Exactly one member is set."""

    custom_metric_config: Optional[AutomatedEvaluationCustomMetricConfig] = Field(
        default=UNSET, alias="customMetricConfig"
    )


class AutomatedEvaluationConfigDict(TypedDict):
    dataset_metric_configs: list[EvaluationDatasetMetricConfigDict]
    evaluator_model_config: NotRequired[EvaluatorModelConfigDict]
    custom_metric_config: NotRequired[AutomatedEvaluationCustomMetricConfigDict]
