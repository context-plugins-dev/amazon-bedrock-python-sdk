from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_response_stream import FlowResponseStream, FlowResponseStreamDict


class InvokeFlowResponse(SdkBaseModel):
    response_stream: FlowResponseStream = Field(alias="responseStream")
    """Exactly one member is set."""

    execution_id: Optional[str] = Field(default=UNSET, alias="executionId")
    """The unique identifier for the current flow execution."""


class InvokeFlowResponseDict(TypedDict):
    response_stream: FlowResponseStreamDict
    execution_id: NotRequired[str]
