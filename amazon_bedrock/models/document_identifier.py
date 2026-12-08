from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_s3_location import BedrockAgentS3Location, BedrockAgentS3LocationDict
from .custom_document_identifier import CustomDocumentIdentifier, CustomDocumentIdentifierDict
from .enums.data_source_type_amazon_bedrock_documents_api import DataSourceTypeAmazonBedrockDocumentsApiOrStr


class DocumentIdentifier(SdkBaseModel):
    data_source_type: DataSourceTypeAmazonBedrockDocumentsApiOrStr = Field(alias="dataSourceType")
    """The type of data source connected to the knowledge base that contains the document."""

    s3: Optional[BedrockAgentS3Location] = UNSET
    custom: Optional[CustomDocumentIdentifier] = UNSET


class DocumentIdentifierDict(TypedDict):
    data_source_type: DataSourceTypeAmazonBedrockDocumentsApiOrStr
    s3: NotRequired[BedrockAgentS3LocationDict]
    custom: NotRequired[CustomDocumentIdentifierDict]
