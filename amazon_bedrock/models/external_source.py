from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .byte_content_doc import ByteContentDoc, ByteContentDocDict
from .enums.source_type_amazon_bedrock_evaluation_jobs_api import SourceTypeAmazonBedrockEvaluationJobsApiOrStr
from .s3_object_doc import S3ObjectDoc, S3ObjectDocDict


class ExternalSource(SdkBaseModel):
    source_type: SourceTypeAmazonBedrockEvaluationJobsApiOrStr = Field(alias="sourceType")
    """The source type of the external source wrapper object."""

    s3_location: Optional[S3ObjectDoc] = Field(default=UNSET, alias="s3Location")
    byte_content: Optional[ByteContentDoc] = Field(default=UNSET, alias="byteContent")


class ExternalSourceDict(TypedDict):
    source_type: SourceTypeAmazonBedrockEvaluationJobsApiOrStr
    s3_location: NotRequired[S3ObjectDocDict]
    byte_content: NotRequired[ByteContentDocDict]
