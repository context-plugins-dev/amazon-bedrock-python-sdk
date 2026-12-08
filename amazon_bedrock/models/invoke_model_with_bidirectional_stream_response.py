from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .invoke_model_with_bidirectional_stream_output import (
    InvokeModelWithBidirectionalStreamOutput,
    InvokeModelWithBidirectionalStreamOutputDict,
)


class InvokeModelWithBidirectionalStreamResponse(SdkBaseModel):
    body: InvokeModelWithBidirectionalStreamOutput
    """Exactly one member is set."""


class InvokeModelWithBidirectionalStreamResponseDict(TypedDict):
    body: InvokeModelWithBidirectionalStreamOutputDict
