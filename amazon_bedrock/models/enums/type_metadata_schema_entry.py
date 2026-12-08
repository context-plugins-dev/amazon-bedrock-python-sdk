from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMetadataSchemaEntry(str, Enum):
    """The MetadataValueType."""

    STRING = "STRING"
    STRINGLIST = "STRINGLIST"
    NUMBER = "NUMBER"

    __str__ = str.__str__


TypeMetadataSchemaEntryOrStr: TypeAlias = Annotated[
    TypeMetadataSchemaEntry | str, open_enum_validator(TypeMetadataSchemaEntry)
]
