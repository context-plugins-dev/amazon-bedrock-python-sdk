from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMetadataConfiguration(str, Enum):
    """The data type of the custom metadata field. Valid values are STRING and STRING_LIST."""

    STRING = "STRING"
    STRING_LIST = "STRING_LIST"

    __str__ = str.__str__


TypeMetadataConfigurationOrStr: TypeAlias = Annotated[
    TypeMetadataConfiguration | str, open_enum_validator(TypeMetadataConfiguration)
]
