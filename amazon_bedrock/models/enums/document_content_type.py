from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DocumentContentType(str, Enum):
    """The content type of the source document (e.g., text/plain, application/pdf)."""

    PDF = "pdf"
    TXT = "txt"

    __str__ = str.__str__


DocumentContentTypeOrStr: TypeAlias = Annotated[DocumentContentType | str, open_enum_validator(DocumentContentType)]
