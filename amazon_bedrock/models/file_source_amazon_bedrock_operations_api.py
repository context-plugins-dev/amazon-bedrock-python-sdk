from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .byte_content_file import ByteContentFile, ByteContentFileDict
from .enums.source_type_file_source import SourceTypeFileSourceOrStr
from .s3_object_file import S3ObjectFile, S3ObjectFileDict


class FileSourceAmazonBedrockOperationsApi(SdkBaseModel):
    source_type: SourceTypeFileSourceOrStr = Field(alias="sourceType")
    """The source type of the files to attach."""

    s3_location: Optional[S3ObjectFile] = Field(default=UNSET, alias="s3Location")
    byte_content: Optional[ByteContentFile] = Field(default=UNSET, alias="byteContent")


class FileSourceAmazonBedrockOperationsApiDict(TypedDict):
    source_type: SourceTypeFileSourceOrStr
    s3_location: NotRequired[S3ObjectFileDict]
    byte_content: NotRequired[ByteContentFileDict]
