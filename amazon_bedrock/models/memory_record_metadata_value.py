from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemoryRecordMetadataValue(SdkBaseModel):
    """Exactly one member is set."""

    string_value: Optional[str] = Field(default=UNSET, alias="stringValue")
    """A string value."""

    string_list_value: Optional[list[str]] = Field(default=UNSET, alias="stringListValue")
    """A list of string values."""

    number_value: Optional[float] = Field(default=UNSET, alias="numberValue")
    """A numeric value."""

    date_time_value: Optional[str] = Field(default=UNSET, alias="dateTimeValue")
    """A timestamp value in ISO 8601 UTC format."""


class MemoryRecordMetadataValueDict(TypedDict):
    string_value: NotRequired[str]
    string_list_value: NotRequired[list[str]]
    number_value: NotRequired[float]
    date_time_value: NotRequired[str]
