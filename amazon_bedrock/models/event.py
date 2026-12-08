from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .branch import Branch, BranchDict
from .metadata_value import MetadataValue, MetadataValueDict
from .payload_type import PayloadType, PayloadTypeDict


class Event(SdkBaseModel):
    memory_id: str = Field(alias="memoryId")
    """The identifier of the AgentCore Memory resource containing the event."""

    actor_id: str = Field(alias="actorId")
    """The identifier of the actor associated with the event."""

    session_id: str = Field(alias="sessionId")
    """The identifier of the session containing the event."""

    event_id: str = Field(alias="eventId")
    """The unique identifier of the event."""

    event_timestamp: str = Field(alias="eventTimestamp")
    """The timestamp when the event occurred."""

    payload: list[PayloadType]
    """The content payload of the event."""

    branch: Optional[Branch] = UNSET
    metadata: Optional[dict[str, MetadataValue]] = UNSET
    """Metadata associated with an event."""


class EventDict(TypedDict):
    memory_id: str
    actor_id: str
    session_id: str
    event_id: str
    event_timestamp: str
    payload: list[PayloadTypeDict]
    branch: NotRequired[BranchDict]
    metadata: NotRequired[dict[str, MetadataValueDict]]
