from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .invocation_step_payload import InvocationStepPayload, InvocationStepPayloadDict


class SessionsInvocationStepsRequest(SdkBaseModel):
    invocation_identifier: str = Field(alias="invocationIdentifier")
    """The unique identifier (in UUID format) of the invocation to add the invocation step to."""

    invocation_step_time: RFC3339DateTime = Field(alias="invocationStepTime")
    """The timestamp for when the invocation step occurred."""

    payload: InvocationStepPayload
    """Exactly one member is set."""

    invocation_step_id: Optional[str] = Field(default=UNSET, alias="invocationStepId")
    """The unique identifier of the invocation step in UUID format."""


class SessionsInvocationStepsRequestDict(TypedDict):
    invocation_identifier: str
    invocation_step_time: RFC3339DateTime
    payload: InvocationStepPayloadDict
    invocation_step_id: NotRequired[str]
