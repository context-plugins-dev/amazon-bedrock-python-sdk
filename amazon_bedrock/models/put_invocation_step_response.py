from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutInvocationStepResponse(SdkBaseModel):
    invocation_step_id: str = Field(alias="invocationStepId")
    """The unique identifier of the invocation step in UUID format."""


class PutInvocationStepResponseDict(TypedDict):
    invocation_step_id: str
