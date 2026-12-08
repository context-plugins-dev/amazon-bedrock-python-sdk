from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BidirectionalInputPayloadPart(SdkBaseModel):
    bytes_: Optional[str] = Field(default=UNSET, alias="bytes")
    """The audio content for the bidirectional input."""


class BidirectionalInputPayloadPartDict(TypedDict):
    bytes_: NotRequired[str]
