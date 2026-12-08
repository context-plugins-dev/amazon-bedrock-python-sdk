from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDataAutomationStatusRequest(SdkBaseModel):
    invocation_arn: str = Field(alias="invocationArn")
    """Invocation arn."""


class GetDataAutomationStatusRequestDict(TypedDict):
    invocation_arn: str
