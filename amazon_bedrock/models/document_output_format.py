from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .document_output_additional_file_format import (
    DocumentOutputAdditionalFileFormat,
    DocumentOutputAdditionalFileFormatDict,
)
from .document_output_text_format import DocumentOutputTextFormat, DocumentOutputTextFormatDict


class DocumentOutputFormat(SdkBaseModel):
    text_format: DocumentOutputTextFormat = Field(alias="textFormat")
    additional_file_format: DocumentOutputAdditionalFileFormat = Field(alias="additionalFileFormat")


class DocumentOutputFormatDict(TypedDict):
    text_format: DocumentOutputTextFormatDict
    additional_file_format: DocumentOutputAdditionalFileFormatDict
