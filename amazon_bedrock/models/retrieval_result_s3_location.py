from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalResultS3Location(SdkBaseModel):
    uri: Optional[str] = UNSET
    """The S3 URI for the data source location."""


class RetrievalResultS3LocationDict(TypedDict):
    uri: NotRequired[str]
