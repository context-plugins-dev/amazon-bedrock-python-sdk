from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HarnessToolResultMetadataBlockDelta(SdkBaseModel):
    metadata: str
    """The partial JSON-string fragment of the tool result metadata."""


class HarnessToolResultMetadataBlockDeltaDict(TypedDict):
    metadata: str
