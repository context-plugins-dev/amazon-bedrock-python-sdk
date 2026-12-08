from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatDocumentBlock(str, Enum):
    """The format of a document, or its extension."""

    PDF = "pdf"
    CSV = "csv"
    DOC = "doc"
    DOCX = "docx"
    XLS = "xls"
    XLSX = "xlsx"
    HTML = "html"
    TXT = "txt"
    MD = "md"

    __str__ = str.__str__


FormatDocumentBlockOrStr: TypeAlias = Annotated[FormatDocumentBlock | str, open_enum_validator(FormatDocumentBlock)]
