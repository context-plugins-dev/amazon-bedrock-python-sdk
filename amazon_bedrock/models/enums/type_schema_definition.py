from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSchemaDefinition(str, Enum):
    """The type of the schema definition. This field specifies the data type of the schema."""

    STRING = "string"
    NUMBER = "number"
    OBJECT = "object"
    ARRAY = "array"
    BOOLEAN = "boolean"
    INTEGER = "integer"

    __str__ = str.__str__


TypeSchemaDefinitionOrStr: TypeAlias = Annotated[TypeSchemaDefinition | str, open_enum_validator(TypeSchemaDefinition)]
