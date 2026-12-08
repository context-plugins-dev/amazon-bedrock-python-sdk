from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_record_metadata_value import MemoryRecordMetadataValue, MemoryRecordMetadataValueDict


class MemoryRecordRightExpression(SdkBaseModel):
    """Exactly one member is set."""

    metadata_value: Optional[MemoryRecordMetadataValue] = Field(default=UNSET, alias="metadataValue")
    """Exactly one member is set."""


class MemoryRecordRightExpressionDict(TypedDict):
    metadata_value: NotRequired[MemoryRecordMetadataValueDict]
