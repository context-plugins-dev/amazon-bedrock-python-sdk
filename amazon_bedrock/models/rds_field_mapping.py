from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RdsFieldMapping(SdkBaseModel):
    primary_key_field: str = Field(alias="primaryKeyField")
    """The name of the field in which Amazon Bedrock stores the ID for each entry."""

    vector_field: str = Field(alias="vectorField")
    """The name of the field in which Amazon Bedrock stores the vector embeddings for your data sources."""

    text_field: str = Field(alias="textField")
    """The name of the field in which Amazon Bedrock stores the raw text from your data. The text is split according to
    the chunking strategy you choose."""

    metadata_field: str = Field(alias="metadataField")
    """The name of the field in which Amazon Bedrock stores metadata about the vector store."""

    custom_metadata_field: Optional[str] = Field(default=UNSET, alias="customMetadataField")
    """Provide a name for the universal metadata field where Amazon Bedrock will store any custom metadata from your
    data source."""


class RdsFieldMappingDict(TypedDict):
    primary_key_field: str
    vector_field: str
    text_field: str
    metadata_field: str
    custom_metadata_field: NotRequired[str]
