from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .span import Span, SpanDict


class TextResponsePart(SdkBaseModel):
    text: Optional[str] = UNSET
    """The part of the generated text that contains a citation."""

    span: Optional[Span] = UNSET


class TextResponsePartDict(TypedDict):
    text: NotRequired[str]
    span: NotRequired[SpanDict]
