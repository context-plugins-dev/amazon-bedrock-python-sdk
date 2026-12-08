from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .branch import Branch, BranchDict
from .enums.extraction_mode import ExtractionModeOrStr
from .extraction_config import ExtractionConfig, ExtractionConfigDict
from .metadata_value import MetadataValue, MetadataValueDict
from .payload_type import PayloadType, PayloadTypeDict


class MemoriesEventsRequest(SdkBaseModel):
    actor_id: str = Field(alias="actorId")
    """The identifier of the actor associated with this event. An actor represents an entity that participates in
    sessions and generates events."""

    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """The identifier of the session in which this event occurs. A session represents a sequence of related events."""

    event_timestamp: str = Field(alias="eventTimestamp")
    """The timestamp when the event occurred. If not specified, the current time is used."""

    payload: list[PayloadType]
    """The content payload of the event. This can include conversational data, JSON data, or binary content."""

    branch: Optional[Branch] = UNSET
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, AgentCore ignores the request, but does not return an error."""

    metadata: Optional[dict[str, MetadataValue]] = UNSET
    """The key-value metadata to attach to the event."""

    extraction_mode: Optional[ExtractionModeOrStr] = Field(default=UNSET, alias="extractionMode")
    """Controls long-term memory extraction for this event. When set to SKIP, the event is stored in short-term memory
    but is excluded from long-term memory extraction. If not specified, the event is processed for extraction as
    usual."""

    extraction_config: Optional[ExtractionConfig] = Field(default=UNSET, alias="extractionConfig")


class MemoriesEventsRequestDict(TypedDict):
    actor_id: str
    session_id: NotRequired[str]
    event_timestamp: str
    payload: list[PayloadTypeDict]
    branch: NotRequired[BranchDict]
    client_token: NotRequired[str]
    metadata: NotRequired[dict[str, MetadataValueDict]]
    extraction_mode: NotRequired[ExtractionModeOrStr]
    extraction_config: NotRequired[ExtractionConfigDict]
