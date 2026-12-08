from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockDocumentsApi(str, Enum):
    """The type of inline content to define."""

    BYTE = "BYTE"
    TEXT = "TEXT"

    __str__ = str.__str__


TypeAmazonBedrockDocumentsApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockDocumentsApi | str, open_enum_validator(TypeAmazonBedrockDocumentsApi)
]
