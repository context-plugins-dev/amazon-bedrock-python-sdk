from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateAdvancedPromptOptimizationJobResponse(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """The Amazon Resource Name (ARN) of the created advanced prompt optimization job."""


class CreateAdvancedPromptOptimizationJobResponseDict(TypedDict):
    job_arn: str
