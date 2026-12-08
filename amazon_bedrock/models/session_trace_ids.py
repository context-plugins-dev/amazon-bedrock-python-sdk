from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SessionTraceIds(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session that contains the traces to evaluate."""

    trace_ids: list[str] = Field(alias="traceIds")
    """The list of trace IDs within the session to evaluate."""


class SessionTraceIdsDict(TypedDict):
    session_id: str
    trace_ids: list[str]
