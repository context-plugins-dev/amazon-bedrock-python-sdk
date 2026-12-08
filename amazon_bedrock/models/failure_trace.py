from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata import Metadata, MetadataDict


class FailureTrace(SdkBaseModel):
    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """The unique identifier of the trace."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason the interaction failed."""

    failure_code: Optional[int] = Field(default=UNSET, alias="failureCode")
    """The failure code for the trace."""

    metadata: Optional[Metadata] = UNSET


class FailureTraceDict(TypedDict):
    trace_id: NotRequired[str]
    failure_reason: NotRequired[str]
    failure_code: NotRequired[int]
    metadata: NotRequired[MetadataDict]
