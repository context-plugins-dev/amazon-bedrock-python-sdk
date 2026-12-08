from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDocumentOutputTextFormat(str, Enum):
    PLAIN_TEXT = "PLAIN_TEXT"
    MARKDOWN = "MARKDOWN"
    HTML = "HTML"
    CSV = "CSV"

    __str__ = str.__str__


TypeDocumentOutputTextFormatOrStr: TypeAlias = Annotated[
    TypeDocumentOutputTextFormat | str, open_enum_validator(TypeDocumentOutputTextFormat)
]
