from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_metadata_attribute_value import TypeMetadataAttributeValueOrStr


class MetadataAttributeValue(SdkBaseModel):
    type_: TypeMetadataAttributeValueOrStr = Field(alias="type")
    """The type of the metadata attribute."""

    number_value: Optional[float] = Field(default=UNSET, alias="numberValue")
    """The value of the numeric metadata attribute."""

    boolean_value: Optional[bool] = Field(default=UNSET, alias="booleanValue")
    """The value of the Boolean metadata attribute."""

    string_value: Optional[str] = Field(default=UNSET, alias="stringValue")
    """The value of the string metadata attribute."""

    string_list_value: Optional[list[str]] = Field(default=UNSET, alias="stringListValue")
    """An array of strings that define the value of the metadata attribute."""


class MetadataAttributeValueDict(TypedDict):
    type_: TypeMetadataAttributeValueOrStr
    number_value: NotRequired[float]
    boolean_value: NotRequired[bool]
    string_value: NotRequired[str]
    string_list_value: NotRequired[list[str]]
