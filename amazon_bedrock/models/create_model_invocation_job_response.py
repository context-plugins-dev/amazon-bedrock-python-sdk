from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateModelInvocationJobResponse(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """The Amazon Resource Name (ARN) of the batch inference job."""


class CreateModelInvocationJobResponseDict(TypedDict):
    job_arn: str
