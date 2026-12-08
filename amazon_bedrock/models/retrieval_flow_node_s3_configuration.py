from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RetrievalFlowNodeS3Configuration(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name of the Amazon S3 bucket from which to retrieve data."""


class RetrievalFlowNodeS3ConfigurationDict(TypedDict):
    bucket_name: str
