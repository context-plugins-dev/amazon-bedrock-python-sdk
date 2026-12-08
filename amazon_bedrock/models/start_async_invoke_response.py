from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartAsyncInvokeResponse(SdkBaseModel):
    invocation_arn: str = Field(alias="invocationArn")
    """The ARN of the invocation."""


class StartAsyncInvokeResponseDict(TypedDict):
    invocation_arn: str
