from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateEvaluationJobResponse(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """The Amazon Resource Name (ARN) of the evaluation job."""


class CreateEvaluationJobResponseDict(TypedDict):
    job_arn: str
