from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LeftExpression(SdkBaseModel):
    """Exactly one member is set."""

    metadata_key: Optional[str] = Field(default=UNSET, alias="metadataKey")
    """Key associated with the metadata in an event."""


class LeftExpressionDict(TypedDict):
    metadata_key: NotRequired[str]
