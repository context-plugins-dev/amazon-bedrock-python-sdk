from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvokeBlueprintOptimizationAsyncResponse(SdkBaseModel):
    invocation_arn: str = Field(alias="invocationArn")
    """ARN of the blueprint optimization job"""


class InvokeBlueprintOptimizationAsyncResponseDict(TypedDict):
    invocation_arn: str
