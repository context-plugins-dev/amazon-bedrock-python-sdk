from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.output_format_amazon_bedrock_operations_api import OutputFormatAmazonBedrockOperationsApiOrStr
from .user_context import UserContext, UserContextDict


class KnowledgebasesDatasourcesDocumentsDocumentIdContentRequest(SdkBaseModel):
    media_id: Optional[str] = Field(default=UNSET, alias="mediaId")
    """The unique identifier (in UUID format) of an image embedded in the specified document. Set this parameter to the
    _media_id value in the metadata of the corresponding Retrieve result. If you specify this parameter, the response
    contains a pre-signed URL for the image instead of the document, and you must omit outputFormat or set it to RAW."""

    output_format: Optional[OutputFormatAmazonBedrockOperationsApiOrStr] = Field(default=UNSET, alias="outputFormat")
    """The output format for the content. You can specify one of the following values: RAW Returns the original
    document, or the selected image if you specify mediaId. EXTRACTED Returns parsed document text as JSON. If you omit
    this parameter, the default is RAW. You can't use EXTRACTED with mediaId."""

    user_context: Optional[UserContext] = Field(default=UNSET, alias="userContext")


class KnowledgebasesDatasourcesDocumentsDocumentIdContentRequestDict(TypedDict):
    media_id: NotRequired[str]
    output_format: NotRequired[OutputFormatAmazonBedrockOperationsApiOrStr]
    user_context: NotRequired[UserContextDict]
