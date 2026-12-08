from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Span(SdkBaseModel):
    start: Optional[int] = UNSET
    """Where the text with a citation starts in the generated output."""

    end: Optional[int] = UNSET
    """Where the text with a citation ends in the generated output."""


class SpanDict(TypedDict):
    start: NotRequired[int]
    end: NotRequired[int]
