from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpenSearchManagedClusterFieldMapping(SdkBaseModel):
    vector_field: str = Field(alias="vectorField")
    """The name of the field in which Amazon Bedrock stores the vector embeddings for your data sources."""

    text_field: str = Field(alias="textField")
    """The name of the field in which Amazon Bedrock stores the raw text from your data. The text is split according to
    the chunking strategy you choose."""

    metadata_field: str = Field(alias="metadataField")
    """The name of the field in which Amazon Bedrock stores metadata about the vector store."""


class OpenSearchManagedClusterFieldMappingDict(TypedDict):
    vector_field: str
    text_field: str
    metadata_field: str
