from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RetrieveAndGenerateInput(SdkBaseModel):
    text: str
    """The query made to the knowledge base, in characters."""


class RetrieveAndGenerateInputDict(TypedDict):
    text: str
