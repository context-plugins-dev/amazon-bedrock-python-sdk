from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NeptuneAnalyticsFieldMapping(SdkBaseModel):
    text_field: str = Field(alias="textField")
    """The name of the field in which Amazon Bedrock stores the raw text from your data. The text is split according to
    the chunking strategy you choose."""

    metadata_field: str = Field(alias="metadataField")
    """The name of the field in which Amazon Bedrock stores metadata about the vector store."""


class NeptuneAnalyticsFieldMappingDict(TypedDict):
    text_field: str
    metadata_field: str
