from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3Source(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """Amazon S3 URI of the JSONL file (for example, s3://my-bucket/path/to/examples.jsonl)."""


class S3SourceDict(TypedDict):
    s3_uri: str
