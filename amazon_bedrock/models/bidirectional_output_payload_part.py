from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BidirectionalOutputPayloadPart(SdkBaseModel):
    bytes_: Optional[str] = Field(default=UNSET, alias="bytes")
    """The speech output of the bidirectional stream."""


class BidirectionalOutputPayloadPartDict(TypedDict):
    bytes_: NotRequired[str]
