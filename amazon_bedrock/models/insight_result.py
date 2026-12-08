from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .insight_root_cause import InsightRootCause, InsightRootCauseDict
from .sample_session import SampleSession, SampleSessionDict


class InsightResult(SdkBaseModel):
    type_: Literal["FAILURE"] = Field(default="FAILURE", alias="type")
    """The type of insight. FAILURE indicates a group of related failures."""

    name: str
    """A generated label for the insight. The name is not an identifier and can differ between batch evaluations."""

    description: str
    """A description of the failure pattern that the insight represents."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the insight was generated."""

    affected_session_count: Optional[int] = Field(default=UNSET, alias="affectedSessionCount")
    """The number of distinct sessions affected by the insight."""

    sample_sessions: Optional[list[SampleSession]] = Field(default=UNSET, alias="sampleSessions")
    """A sample of up to 10 sessions affected by the insight. Returned only when the insight has no root causes.
    Otherwise, sample sessions are returned for each root cause."""

    root_causes: Optional[list[InsightRootCause]] = Field(default=UNSET, alias="rootCauses")
    """The root causes identified for the insight."""


class InsightResultDict(TypedDict):
    type_: Literal["FAILURE"]
    name: str
    description: str
    created_at: str
    affected_session_count: NotRequired[int]
    sample_sessions: NotRequired[list[SampleSessionDict]]
    root_causes: NotRequired[list[InsightRootCauseDict]]
