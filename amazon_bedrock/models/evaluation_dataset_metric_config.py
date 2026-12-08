from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.task_type import TaskTypeOrStr
from .evaluation_dataset import EvaluationDataset, EvaluationDatasetDict


class EvaluationDatasetMetricConfig(SdkBaseModel):
    task_type: TaskTypeOrStr = Field(alias="taskType")
    """The the type of task you want to evaluate for your evaluation job. This applies only to model evaluation jobs and
    is ignored for knowledge base evaluation jobs."""

    dataset: EvaluationDataset
    metric_names: list[str] = Field(alias="metricNames")
    """The names of the metrics you want to use for your evaluation job. For knowledge base evaluation jobs that
    evaluate retrieval only, valid values are "Builtin.ContextRelevance", "Builtin.ContextCoverage". For knowledge base
    evaluation jobs that evaluate retrieval with response generation, valid values are "Builtin.Correctness",
    "Builtin.Completeness", "Builtin.Helpfulness", "Builtin.LogicalCoherence", "Builtin.Faithfulness",
    "Builtin.Harmfulness", "Builtin.Stereotyping", "Builtin.Refusal". For automated model evaluation jobs, valid values
    are "Builtin.Accuracy", "Builtin.Robustness", and "Builti"""


class EvaluationDatasetMetricConfigDict(TypedDict):
    task_type: TaskTypeOrStr
    dataset: EvaluationDatasetDict
    metric_names: list[str]
