from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateModelCustomizationJobResponse(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """Amazon Resource Name (ARN) of the fine tuning job"""


class CreateModelCustomizationJobResponseDict(TypedDict):
    job_arn: str
