from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failure_span_detail import FailureSpanDetail, FailureSpanDetailDict


class AffectedSession(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier of the affected session."""

    explanation: str
    """An explanation of how the failure manifested in this session."""

    fix_type: str = Field(alias="fixType")
    """The type of fix recommended for this failure."""

    recommendation: str
    """The specific fix recommendation for this session."""

    failure_spans: list[FailureSpanDetail] = Field(alias="failureSpans")
    """The list of spans where failures were detected in this session."""


class AffectedSessionDict(TypedDict):
    session_id: str
    explanation: str
    fix_type: str
    recommendation: str
    failure_spans: list[FailureSpanDetailDict]
