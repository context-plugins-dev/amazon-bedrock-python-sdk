from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_delete_advanced_prompt_optimization_job_error import (
    BatchDeleteAdvancedPromptOptimizationJobError,
    BatchDeleteAdvancedPromptOptimizationJobErrorDict,
)
from .batch_delete_advanced_prompt_optimization_job_item import (
    BatchDeleteAdvancedPromptOptimizationJobItem,
    BatchDeleteAdvancedPromptOptimizationJobItemDict,
)


class BatchDeleteAdvancedPromptOptimizationJobResponse(SdkBaseModel):
    errors: list[BatchDeleteAdvancedPromptOptimizationJobError]
    """A list of errors encountered during batch deletion."""

    advanced_prompt_optimization_jobs: list[BatchDeleteAdvancedPromptOptimizationJobItem] = Field(
        alias="advancedPromptOptimizationJobs"
    )
    """A list of successfully deleted advanced prompt optimization jobs."""


class BatchDeleteAdvancedPromptOptimizationJobResponseDict(TypedDict):
    errors: list[BatchDeleteAdvancedPromptOptimizationJobErrorDict]
    advanced_prompt_optimization_jobs: list[BatchDeleteAdvancedPromptOptimizationJobItemDict]
