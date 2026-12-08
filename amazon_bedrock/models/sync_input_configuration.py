from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SyncInputConfiguration(SdkBaseModel):
    bytes_: Optional[str] = Field(default=UNSET, alias="bytes")
    """Input data as bytes"""

    s3_uri: Optional[str] = Field(default=UNSET, alias="s3Uri")
    """S3 URI of the input data"""


class SyncInputConfigurationDict(TypedDict):
    bytes_: NotRequired[str]
    s3_uri: NotRequired[str]
