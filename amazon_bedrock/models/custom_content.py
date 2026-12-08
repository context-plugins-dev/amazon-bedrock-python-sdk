from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_document_identifier import CustomDocumentIdentifier, CustomDocumentIdentifierDict
from .custom_s3_location import CustomS3Location, CustomS3LocationDict
from .enums.source_type_amazon_bedrock_documents_api import SourceTypeAmazonBedrockDocumentsApiOrStr
from .inline_content import InlineContent, InlineContentDict


class CustomContent(SdkBaseModel):
    custom_document_identifier: CustomDocumentIdentifier = Field(alias="customDocumentIdentifier")
    source_type: SourceTypeAmazonBedrockDocumentsApiOrStr = Field(alias="sourceType")
    """The source of the data to ingest."""

    s3_location: Optional[CustomS3Location] = Field(default=UNSET, alias="s3Location")
    inline_content: Optional[InlineContent] = Field(default=UNSET, alias="inlineContent")


class CustomContentDict(TypedDict):
    custom_document_identifier: CustomDocumentIdentifierDict
    source_type: SourceTypeAmazonBedrockDocumentsApiOrStr
    s3_location: NotRequired[CustomS3LocationDict]
    inline_content: NotRequired[InlineContentDict]
