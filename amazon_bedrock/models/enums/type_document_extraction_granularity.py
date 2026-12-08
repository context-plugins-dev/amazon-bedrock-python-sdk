from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDocumentExtractionGranularity(str, Enum):
    DOCUMENT = "DOCUMENT"
    PAGE = "PAGE"
    ELEMENT = "ELEMENT"
    WORD = "WORD"
    LINE = "LINE"

    __str__ = str.__str__


TypeDocumentExtractionGranularityOrStr: TypeAlias = Annotated[
    TypeDocumentExtractionGranularity | str, open_enum_validator(TypeDocumentExtractionGranularity)
]
