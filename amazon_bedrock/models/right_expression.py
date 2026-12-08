from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata_value import MetadataValue, MetadataValueDict


class RightExpression(SdkBaseModel):
    """Exactly one member is set."""

    metadata_value: Optional[MetadataValue] = Field(default=UNSET, alias="metadataValue")
    """Exactly one member is set."""


class RightExpressionDict(TypedDict):
    metadata_value: NotRequired[MetadataValueDict]
