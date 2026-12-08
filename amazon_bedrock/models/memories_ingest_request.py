from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .content_source import ContentSource, ContentSourceDict
from .extraction_config import ExtractionConfig, ExtractionConfigDict
from .metadata_value import MetadataValue, MetadataValueDict


class MemoriesIngestRequest(SdkBaseModel):
    source: ContentSource
    """Exactly one member is set."""

    content_timestamp: str = Field(alias="contentTimestamp")
    """The timestamp of when the content occurred."""

    actor_id: str = Field(alias="actorId")
    """The identifier of the actor associated with this content. An actor represents an entity that participates in
    sessions and generates content."""

    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """The identifier of the session that the content belongs to. If not provided, a session identifier is generated and
    returned in the response."""

    extraction_config: Optional[ExtractionConfig] = Field(default=UNSET, alias="extractionConfig")
    metadata: Optional[dict[str, MetadataValue]] = UNSET
    """The key-value metadata to attach to the content."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, AgentCore ignores the request, but does not return an error."""


class MemoriesIngestRequestDict(TypedDict):
    source: ContentSourceDict
    content_timestamp: str
    actor_id: str
    session_id: NotRequired[str]
    extraction_config: NotRequired[ExtractionConfigDict]
    metadata: NotRequired[dict[str, MetadataValueDict]]
    client_token: NotRequired[str]
