from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgenticRetrieveSourceRetriever(SdkBaseModel):
    identifier: str
    """The unique identifier of the source retriever."""


class AgenticRetrieveSourceRetrieverDict(TypedDict):
    identifier: str
