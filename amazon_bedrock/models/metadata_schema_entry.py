from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_extraction_config import (
    BedrockAgentcoreControlExtractionConfig,
    BedrockAgentcoreControlExtractionConfigDict,
)
from .enums.extraction_type import ExtractionTypeOrStr
from .enums.type_metadata_schema_entry import TypeMetadataSchemaEntryOrStr


class MetadataSchemaEntry(SdkBaseModel):
    key: str
    """The metadata field name. Must match an indexed key to be queryable via metadata filters."""

    type_: Optional[TypeMetadataSchemaEntryOrStr] = Field(default=UNSET, alias="type")
    """The MetadataValueType."""

    extraction_type: Optional[ExtractionTypeOrStr] = Field(default=UNSET, alias="extractionType")
    """Specifies whether the metadata value is extracted by the LLM or passed through deterministically from the
    event."""

    extraction_config: Optional[BedrockAgentcoreControlExtractionConfig] = Field(
        default=UNSET, alias="extractionConfig"
    )
    """Exactly one member is set."""


class MetadataSchemaEntryDict(TypedDict):
    key: str
    type_: NotRequired[TypeMetadataSchemaEntryOrStr]
    extraction_type: NotRequired[ExtractionTypeOrStr]
    extraction_config: NotRequired[BedrockAgentcoreControlExtractionConfigDict]
