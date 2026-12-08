from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OutputConfiguration(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """S3 Uri"""


class OutputConfigurationDict(TypedDict):
    s3_uri: str
