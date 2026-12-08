from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OutputDataConfig(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """The S3 URI where the output data is stored."""


class OutputDataConfigDict(TypedDict):
    s3_uri: str
