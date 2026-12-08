from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRetrievalResultContent(str, Enum):
    """The type of content in the retrieval result."""

    TEXT = "TEXT"
    IMAGE = "IMAGE"
    ROW = "ROW"
    AUDIO = "AUDIO"
    VIDEO = "VIDEO"

    __str__ = str.__str__


TypeRetrievalResultContentOrStr: TypeAlias = Annotated[
    TypeRetrievalResultContent | str, open_enum_validator(TypeRetrievalResultContent)
]
