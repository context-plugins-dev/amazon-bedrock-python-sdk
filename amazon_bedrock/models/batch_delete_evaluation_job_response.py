from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_delete_evaluation_job_error import BatchDeleteEvaluationJobError, BatchDeleteEvaluationJobErrorDict
from .batch_delete_evaluation_job_item import BatchDeleteEvaluationJobItem, BatchDeleteEvaluationJobItemDict


class BatchDeleteEvaluationJobResponse(SdkBaseModel):
    errors: list[BatchDeleteEvaluationJobError]
    """A JSON object containing the HTTP status codes and the ARNs of evaluation jobs that failed to be deleted."""

    evaluation_jobs: list[BatchDeleteEvaluationJobItem] = Field(alias="evaluationJobs")
    """The list of evaluation jobs for deletion."""


class BatchDeleteEvaluationJobResponseDict(TypedDict):
    errors: list[BatchDeleteEvaluationJobErrorDict]
    evaluation_jobs: list[BatchDeleteEvaluationJobItemDict]
