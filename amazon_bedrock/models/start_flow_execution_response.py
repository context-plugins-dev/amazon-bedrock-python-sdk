from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartFlowExecutionResponse(SdkBaseModel):
    execution_arn: Optional[str] = Field(default=UNSET, alias="executionArn")
    """The Amazon Resource Name (ARN) that uniquely identifies the flow execution."""


class StartFlowExecutionResponseDict(TypedDict):
    execution_arn: NotRequired[str]
