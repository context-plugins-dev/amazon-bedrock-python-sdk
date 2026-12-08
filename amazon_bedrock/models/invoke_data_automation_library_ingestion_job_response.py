from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvokeDataAutomationLibraryIngestionJobResponse(SdkBaseModel):
    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """ARN of the DataAutomationLibraryIngestionJob"""


class InvokeDataAutomationLibraryIngestionJobResponseDict(TypedDict):
    job_arn: NotRequired[str]
