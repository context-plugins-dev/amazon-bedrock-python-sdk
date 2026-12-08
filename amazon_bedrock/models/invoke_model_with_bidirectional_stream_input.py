from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bidirectional_input_payload_part import BidirectionalInputPayloadPart, BidirectionalInputPayloadPartDict


class InvokeModelWithBidirectionalStreamInput(SdkBaseModel):
    """Exactly one member is set."""

    chunk: Optional[BidirectionalInputPayloadPart] = UNSET


class InvokeModelWithBidirectionalStreamInputDict(TypedDict):
    chunk: NotRequired[BidirectionalInputPayloadPartDict]
