from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgenticRetrieveResponseEvent(SdkBaseModel):
    text: str
    """The generated text chunk."""


class AgenticRetrieveResponseEventDict(TypedDict):
    text: str
