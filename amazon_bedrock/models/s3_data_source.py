from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3DataSource(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """The URI of the Amazon S3 data source."""


class S3DataSourceDict(TypedDict):
    s3_uri: str
