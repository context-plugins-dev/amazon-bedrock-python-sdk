from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StorageFlowNodeS3Configuration(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name of the Amazon S3 bucket in which to store the input into the node."""


class StorageFlowNodeS3ConfigurationDict(TypedDict):
    bucket_name: str
