from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeBedrockAgentRuntimeMetadataAttributeSchema(str, Enum):
    """The attribute's type."""

    STRING = "STRING"
    NUMBER = "NUMBER"
    BOOLEAN = "BOOLEAN"
    STRING_LIST = "STRING_LIST"

    __str__ = str.__str__


TypeBedrockAgentRuntimeMetadataAttributeSchemaOrStr: TypeAlias = Annotated[
    TypeBedrockAgentRuntimeMetadataAttributeSchema | str,
    open_enum_validator(TypeBedrockAgentRuntimeMetadataAttributeSchema),
]
