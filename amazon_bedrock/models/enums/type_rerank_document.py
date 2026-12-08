from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRerankDocument(str, Enum):
    """The type of document to rerank."""

    TEXT = "TEXT"
    JSON = "JSON"

    __str__ = str.__str__


TypeRerankDocumentOrStr: TypeAlias = Annotated[TypeRerankDocument | str, open_enum_validator(TypeRerankDocument)]
