from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .invoke_harness_stream_output import InvokeHarnessStreamOutput, InvokeHarnessStreamOutputDict


class InvokeHarnessResponse(SdkBaseModel):
    stream: InvokeHarnessStreamOutput
    """Exactly one member is set."""


class InvokeHarnessResponseDict(TypedDict):
    stream: InvokeHarnessStreamOutputDict
