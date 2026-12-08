from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IngestDataOutput(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The identifier of the session that the service ingested the content into. This value echoes the session
    identifier from the request, or the identifier that the service generated when you did not provide one."""


class IngestDataOutputDict(TypedDict):
    session_id: str
