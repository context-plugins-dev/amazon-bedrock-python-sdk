from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemoryRecordLeftExpression(SdkBaseModel):
    """Exactly one member is set."""

    metadata_key: Optional[str] = Field(default=UNSET, alias="metadataKey")
    """The metadata key to filter on."""


class MemoryRecordLeftExpressionDict(TypedDict):
    metadata_key: NotRequired[str]
