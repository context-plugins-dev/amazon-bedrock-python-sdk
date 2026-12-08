from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_extraction_job_filter_input import StatusExtractionJobFilterInputOrStr


class ExtractionJobFilterInput(SdkBaseModel):
    strategy_id: Optional[str] = Field(default=UNSET, alias="strategyId")
    """The memory strategy identifier to filter extraction jobs by. If specified, only extraction jobs with this
    strategy ID are returned."""

    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """The unique identifier of the session. If specified, only extraction jobs with this session ID are returned."""

    actor_id: Optional[str] = Field(default=UNSET, alias="actorId")
    """The identifier of the actor. If specified, only extraction jobs with this actor ID are returned."""

    status: Optional[StatusExtractionJobFilterInputOrStr] = UNSET
    """The status of the extraction job. If specified, only extraction jobs with this status are returned."""


class ExtractionJobFilterInputDict(TypedDict):
    strategy_id: NotRequired[str]
    session_id: NotRequired[str]
    actor_id: NotRequired[str]
    status: NotRequired[StatusExtractionJobFilterInputOrStr]
