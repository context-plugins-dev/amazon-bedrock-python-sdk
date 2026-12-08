from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .invocation_step_payload import InvocationStepPayload, InvocationStepPayloadDict


class InvocationStep(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session containing the invocation step."""

    invocation_id: str = Field(alias="invocationId")
    """The unique identifier (in UUID format) for the invocation that includes the invocation step."""

    invocation_step_id: str = Field(alias="invocationStepId")
    """The unique identifier (in UUID format) for the invocation step."""

    invocation_step_time: RFC3339DateTime = Field(alias="invocationStepTime")
    """The timestamp for when the invocation step was created."""

    payload: InvocationStepPayload
    """Exactly one member is set."""


class InvocationStepDict(TypedDict):
    session_id: str
    invocation_id: str
    invocation_step_id: str
    invocation_step_time: RFC3339DateTime
    payload: InvocationStepPayloadDict
