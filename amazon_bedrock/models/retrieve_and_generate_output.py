from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RetrieveAndGenerateOutput(SdkBaseModel):
    text: str
    """The response generated from querying the knowledge base."""


class RetrieveAndGenerateOutputDict(TypedDict):
    text: str
