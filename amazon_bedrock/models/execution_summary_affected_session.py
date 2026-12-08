from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExecutionSummaryAffectedSession(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session."""

    approach_taken: str = Field(alias="approachTaken")
    """The approach taken by the agent during this session."""

    final_outcome: str = Field(alias="finalOutcome")
    """The final outcome of the session."""


class ExecutionSummaryAffectedSessionDict(TypedDict):
    session_id: str
    approach_taken: str
    final_outcome: str
