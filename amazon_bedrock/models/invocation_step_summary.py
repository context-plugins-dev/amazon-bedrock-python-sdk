from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class InvocationStepSummary(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier for the session associated with the invocation step."""

    invocation_id: str = Field(alias="invocationId")
    """A unique identifier for the invocation in UUID format."""

    invocation_step_id: str = Field(alias="invocationStepId")
    """The unique identifier (in UUID format) for the invocation step."""

    invocation_step_time: RFC3339DateTime = Field(alias="invocationStepTime")
    """The timestamp for when the invocation step was created."""


class InvocationStepSummaryDict(TypedDict):
    session_id: str
    invocation_id: str
    invocation_step_id: str
    invocation_step_time: RFC3339DateTime
