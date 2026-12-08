from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_byte_content_doc import BedrockAgentByteContentDoc, BedrockAgentByteContentDocDict
from .enums.type_amazon_bedrock_documents_api import TypeAmazonBedrockDocumentsApiOrStr
from .text_content_doc import TextContentDoc, TextContentDocDict


class InlineContent(SdkBaseModel):
    type_: TypeAmazonBedrockDocumentsApiOrStr = Field(alias="type")
    """The type of inline content to define."""

    byte_content: Optional[BedrockAgentByteContentDoc] = Field(default=UNSET, alias="byteContent")
    text_content: Optional[TextContentDoc] = Field(default=UNSET, alias="textContent")


class InlineContentDict(TypedDict):
    type_: TypeAmazonBedrockDocumentsApiOrStr
    byte_content: NotRequired[BedrockAgentByteContentDocDict]
    text_content: NotRequired[TextContentDocDict]
