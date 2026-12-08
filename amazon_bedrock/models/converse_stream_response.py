from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .converse_stream_output import ConverseStreamOutput, ConverseStreamOutputDict


class ConverseStreamResponse(SdkBaseModel):
    stream: Optional[ConverseStreamOutput] = UNSET
    """Exactly one member is set."""


class ConverseStreamResponseDict(TypedDict):
    stream: NotRequired[ConverseStreamOutputDict]
