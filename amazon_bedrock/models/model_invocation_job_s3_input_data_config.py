from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.s3_input_format import S3InputFormatOrStr


class ModelInvocationJobS3InputDataConfig(SdkBaseModel):
    s3_input_format: Optional[S3InputFormatOrStr] = Field(default=UNSET, alias="s3InputFormat")
    """The format of the input data."""

    s3_uri: str = Field(alias="s3Uri")
    """The S3 location of the input data."""

    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="s3BucketOwner")
    """The ID of the Amazon Web Services account that owns the S3 bucket containing the input data."""


class ModelInvocationJobS3InputDataConfigDict(TypedDict):
    s3_input_format: NotRequired[S3InputFormatOrStr]
    s3_uri: str
    s3_bucket_owner: NotRequired[str]
