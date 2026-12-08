from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Rationale(SdkBaseModel):
    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """The unique identifier of the trace step."""

    text: Optional[str] = UNSET
    """The reasoning or thought process of the agent, based on the input."""


class RationaleDict(TypedDict):
    trace_id: NotRequired[str]
    text: NotRequired[str]
