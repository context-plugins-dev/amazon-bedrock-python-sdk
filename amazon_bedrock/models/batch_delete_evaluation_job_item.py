from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.job_status_amazon_bedrock_evaluation_jobs_api import JobStatusAmazonBedrockEvaluationJobsApiOrStr


class BatchDeleteEvaluationJobItem(SdkBaseModel):
    job_identifier: str = Field(alias="jobIdentifier")
    """The Amazon Resource Name (ARN) of the evaluation job for deletion."""

    job_status: JobStatusAmazonBedrockEvaluationJobsApiOrStr = Field(alias="jobStatus")
    """The status of the evaluation job for deletion."""


class BatchDeleteEvaluationJobItemDict(TypedDict):
    job_identifier: str
    job_status: JobStatusAmazonBedrockEvaluationJobsApiOrStr
