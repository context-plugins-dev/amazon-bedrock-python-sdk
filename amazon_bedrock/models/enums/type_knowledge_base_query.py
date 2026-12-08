from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeKnowledgeBaseQuery(str, Enum):
    """The type of query being performed."""

    TEXT = "TEXT"
    IMAGE = "IMAGE"

    __str__ = str.__str__


TypeKnowledgeBaseQueryOrStr: TypeAlias = Annotated[
    TypeKnowledgeBaseQuery | str, open_enum_validator(TypeKnowledgeBaseQuery)
]
