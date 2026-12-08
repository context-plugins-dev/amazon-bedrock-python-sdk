from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.application_type import ApplicationTypeOrStr
from .enums.evaluation_task_type import EvaluationTaskTypeOrStr
from .enums.job_type import JobTypeOrStr
from .enums.status_amazon_bedrock_evaluation_jobs_api import StatusAmazonBedrockEvaluationJobsApiOrStr
from .evaluation_inference_config_summary import EvaluationInferenceConfigSummary, EvaluationInferenceConfigSummaryDict


class EvaluationSummary(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """The Amazon Resource Name (ARN) of the evaluation job."""

    job_name: str = Field(alias="jobName")
    """The name for the evaluation job."""

    status: StatusAmazonBedrockEvaluationJobsApiOrStr
    """The current status of the evaluation job."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time the evaluation job was created."""

    job_type: JobTypeOrStr = Field(alias="jobType")
    """Specifies whether the evaluation job is automated or human-based."""

    evaluation_task_types: list[EvaluationTaskTypeOrStr] = Field(alias="evaluationTaskTypes")
    """The type of task for model evaluation."""

    model_identifiers: Optional[list[str]] = Field(default=UNSET, alias="modelIdentifiers")
    """The Amazon Resource Names (ARNs) of the model(s) used for the evaluation job."""

    rag_identifiers: Optional[list[str]] = Field(default=UNSET, alias="ragIdentifiers")
    """The Amazon Resource Names (ARNs) of the knowledge base resources used for a knowledge base evaluation job."""

    evaluator_model_identifiers: Optional[list[str]] = Field(default=UNSET, alias="evaluatorModelIdentifiers")
    """The Amazon Resource Names (ARNs) of the models used to compute the metrics for a knowledge base evaluation
    job."""

    custom_metrics_evaluator_model_identifiers: Optional[list[str]] = Field(
        default=UNSET, alias="customMetricsEvaluatorModelIdentifiers"
    )
    """The Amazon Resource Names (ARNs) of the models used to compute custom metrics in an Amazon Bedrock evaluation
    job."""

    inference_config_summary: Optional[EvaluationInferenceConfigSummary] = Field(
        default=UNSET, alias="inferenceConfigSummary"
    )
    application_type: Optional[ApplicationTypeOrStr] = Field(default=UNSET, alias="applicationType")
    """Specifies whether the evaluation job is for evaluating a model or evaluating a knowledge base (retrieval and
    response generation)."""


class EvaluationSummaryDict(TypedDict):
    job_arn: str
    job_name: str
    status: StatusAmazonBedrockEvaluationJobsApiOrStr
    creation_time: RFC3339DateTime
    job_type: JobTypeOrStr
    evaluation_task_types: list[EvaluationTaskTypeOrStr]
    model_identifiers: NotRequired[list[str]]
    rag_identifiers: NotRequired[list[str]]
    evaluator_model_identifiers: NotRequired[list[str]]
    custom_metrics_evaluator_model_identifiers: NotRequired[list[str]]
    inference_config_summary: NotRequired[EvaluationInferenceConfigSummaryDict]
    application_type: NotRequired[ApplicationTypeOrStr]
