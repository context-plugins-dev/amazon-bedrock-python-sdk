from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .ingest_payload_type import IngestPayloadType, IngestPayloadTypeDict


class InlineMemoryContent(SdkBaseModel):
    payload: list[IngestPayloadType]
    """The list of content payload items to ingest."""


class InlineMemoryContentDict(TypedDict):
    payload: list[IngestPayloadTypeDict]
