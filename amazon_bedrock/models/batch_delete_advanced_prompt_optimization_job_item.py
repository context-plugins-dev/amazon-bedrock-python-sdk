from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.job_status_batch_delete_advanced_prompt_optimization_job_item import (
    JobStatusBatchDeleteAdvancedPromptOptimizationJobItemOrStr,
)


class BatchDeleteAdvancedPromptOptimizationJobItem(SdkBaseModel):
    job_identifier: str = Field(alias="jobIdentifier")
    """The identifier of the deleted job."""

    job_status: JobStatusBatchDeleteAdvancedPromptOptimizationJobItemOrStr = Field(alias="jobStatus")
    """The status of the deleted job."""


class BatchDeleteAdvancedPromptOptimizationJobItemDict(TypedDict):
    job_identifier: str
    job_status: JobStatusBatchDeleteAdvancedPromptOptimizationJobItemOrStr
