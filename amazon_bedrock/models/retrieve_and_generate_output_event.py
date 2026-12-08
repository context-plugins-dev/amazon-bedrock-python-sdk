from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RetrieveAndGenerateOutputEvent(SdkBaseModel):
    text: str
    """A text response."""


class RetrieveAndGenerateOutputEventDict(TypedDict):
    text: str
