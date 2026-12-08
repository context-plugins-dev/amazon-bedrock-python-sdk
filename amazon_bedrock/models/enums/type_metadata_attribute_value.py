from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMetadataAttributeValue(str, Enum):
    """The type of the metadata attribute."""

    BOOLEAN = "BOOLEAN"
    NUMBER = "NUMBER"
    STRING = "STRING"
    STRING_LIST = "STRING_LIST"

    __str__ = str.__str__


TypeMetadataAttributeValueOrStr: TypeAlias = Annotated[
    TypeMetadataAttributeValue | str, open_enum_validator(TypeMetadataAttributeValue)
]
