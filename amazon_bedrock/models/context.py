from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .span_context import SpanContext, SpanContextDict


class Context(SdkBaseModel):
    """Exactly one member is set."""

    span_context: Optional[SpanContext] = Field(default=UNSET, alias="spanContext")


class ContextDict(TypedDict):
    span_context: NotRequired[SpanContextDict]
