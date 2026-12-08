from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomDocumentIdentifier(SdkBaseModel):
    id: str
    """The identifier of the document to ingest into a custom data source."""


class CustomDocumentIdentifierDict(TypedDict):
    id: str
