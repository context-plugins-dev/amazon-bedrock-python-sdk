from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrchestrationExecutor(SdkBaseModel):
    """Exactly one member is set."""

    lambda_: Optional[str] = Field(default=UNSET, alias="lambda")
    """The Amazon Resource Name (ARN) of the Lambda function containing the business logic that is carried out upon
    invoking the action."""


class OrchestrationExecutorDict(TypedDict):
    lambda_: NotRequired[str]
