from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_output_format import DocumentOutputFormat, DocumentOutputFormatDict
from .document_standard_extraction import DocumentStandardExtraction, DocumentStandardExtractionDict
from .document_standard_generative_field import DocumentStandardGenerativeField, DocumentStandardGenerativeFieldDict


class DocumentStandardOutputConfiguration(SdkBaseModel):
    extraction: Optional[DocumentStandardExtraction] = UNSET
    generative_field: Optional[DocumentStandardGenerativeField] = Field(default=UNSET, alias="generativeField")
    output_format: Optional[DocumentOutputFormat] = Field(default=UNSET, alias="outputFormat")


class DocumentStandardOutputConfigurationDict(TypedDict):
    extraction: NotRequired[DocumentStandardExtractionDict]
    generative_field: NotRequired[DocumentStandardGenerativeFieldDict]
    output_format: NotRequired[DocumentOutputFormatDict]
