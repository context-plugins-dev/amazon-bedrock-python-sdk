from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3ObjectDoc(SdkBaseModel):
    uri: str
    """The S3 URI location for the wrapper object of the document."""


class S3ObjectDocDict(TypedDict):
    uri: str
