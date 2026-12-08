from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgenticRetrieveMemoryMetadataFilterLeft(SdkBaseModel):
    """Exactly one member is set."""

    metadata_key: Optional[str] = Field(default=UNSET, alias="metadataKey")
    """The metadata key to filter on."""


class AgenticRetrieveMemoryMetadataFilterLeftDict(TypedDict):
    metadata_key: NotRequired[str]
