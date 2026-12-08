from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_extraction_job_metadata import StatusExtractionJobMetadataOrStr
from .extraction_job_messages import ExtractionJobMessages, ExtractionJobMessagesDict


class ExtractionJobMetadata(SdkBaseModel):
    job_id: str = Field(alias="jobID")
    """The unique identifier for the extraction job."""

    messages: ExtractionJobMessages
    """Exactly one member is set."""

    status: Optional[StatusExtractionJobMetadataOrStr] = UNSET
    """The current status of the extraction job."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The cause of failure, if the job did not complete successfully."""

    strategy_id: Optional[str] = Field(default=UNSET, alias="strategyId")
    """The identifier of the memory strategy for this extraction job."""

    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """The identifier of the session for this extraction job."""

    actor_id: Optional[str] = Field(default=UNSET, alias="actorId")
    """The identifier of the actor for this extraction job."""


class ExtractionJobMetadataDict(TypedDict):
    job_id: str
    messages: ExtractionJobMessagesDict
    status: NotRequired[StatusExtractionJobMetadataOrStr]
    failure_reason: NotRequired[str]
    strategy_id: NotRequired[str]
    session_id: NotRequired[str]
    actor_id: NotRequired[str]
