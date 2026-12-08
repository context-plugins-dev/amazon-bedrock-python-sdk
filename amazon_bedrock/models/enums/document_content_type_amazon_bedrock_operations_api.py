from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DocumentContentTypeAmazonBedrockOperationsApi(str, Enum):
    """The MIME type of the document (e.g., application/pdf, text/plain)."""

    PDF = "pdf"
    TXT = "txt"

    __str__ = str.__str__


DocumentContentTypeAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    DocumentContentTypeAmazonBedrockOperationsApi | str,
    open_enum_validator(DocumentContentTypeAmazonBedrockOperationsApi),
]
