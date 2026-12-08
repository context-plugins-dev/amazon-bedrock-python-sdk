from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata import Metadata, MetadataDict
from .raw_response import RawResponse, RawResponseDict


class RoutingClassifierModelInvocationOutput(SdkBaseModel):
    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """The invocation's trace ID."""

    raw_response: Optional[RawResponse] = Field(default=UNSET, alias="rawResponse")
    metadata: Optional[Metadata] = UNSET


class RoutingClassifierModelInvocationOutputDict(TypedDict):
    trace_id: NotRequired[str]
    raw_response: NotRequired[RawResponseDict]
    metadata: NotRequired[MetadataDict]
