from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata_schema_entry import MetadataSchemaEntry, MetadataSchemaEntryDict


class MemoryRecordSchema(SdkBaseModel):
    metadata_schema: Optional[list[MetadataSchemaEntry]] = Field(default=UNSET, alias="metadataSchema")
    """The metadata field definitions for this strategy."""


class MemoryRecordSchemaDict(TypedDict):
    metadata_schema: NotRequired[list[MetadataSchemaEntryDict]]
