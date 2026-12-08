from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvokeDataAutomationAsyncResponse(SdkBaseModel):
    invocation_arn: str = Field(alias="invocationArn")
    """ARN of the automation job"""


class InvokeDataAutomationAsyncResponseDict(TypedDict):
    invocation_arn: str
