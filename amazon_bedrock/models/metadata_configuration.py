from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.searchability import SearchabilityOrStr
from .enums.type_metadata_configuration import TypeMetadataConfigurationOrStr


class MetadataConfiguration(SdkBaseModel):
    name: str
    """The name of the custom metadata field."""

    type_: TypeMetadataConfigurationOrStr = Field(alias="type")
    """The data type of the custom metadata field. Valid values are STRING and STRING_LIST."""

    searchability: SearchabilityOrStr
    """Specifies whether the custom metadata field is searchable. Valid values: ENABLED – The field is searchable.
    DISABLED – The field is not searchable."""


class MetadataConfigurationDict(TypedDict):
    name: str
    type_: TypeMetadataConfigurationOrStr
    searchability: SearchabilityOrStr
