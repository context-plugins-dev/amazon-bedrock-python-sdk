from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_dataset_metric_config import EvaluationDatasetMetricConfig, EvaluationDatasetMetricConfigDict
from .human_evaluation_custom_metric import HumanEvaluationCustomMetric, HumanEvaluationCustomMetricDict
from .human_workflow_config import HumanWorkflowConfig, HumanWorkflowConfigDict


class HumanEvaluationConfig(SdkBaseModel):
    human_workflow_config: Optional[HumanWorkflowConfig] = Field(default=UNSET, alias="humanWorkflowConfig")
    custom_metrics: Optional[list[HumanEvaluationCustomMetric]] = Field(default=UNSET, alias="customMetrics")
    """A HumanEvaluationCustomMetric object. It contains the names the metrics, how the metrics are to be evaluated, an
    optional description."""

    dataset_metric_configs: list[EvaluationDatasetMetricConfig] = Field(alias="datasetMetricConfigs")
    """Use to specify the metrics, task, and prompt dataset to be used in your model evaluation job."""


class HumanEvaluationConfigDict(TypedDict):
    human_workflow_config: NotRequired[HumanWorkflowConfigDict]
    custom_metrics: NotRequired[list[HumanEvaluationCustomMetricDict]]
    dataset_metric_configs: list[EvaluationDatasetMetricConfigDict]
