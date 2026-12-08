from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeImageExtractionCategory(str, Enum):
    CONTENT_MODERATION = "CONTENT_MODERATION"
    TEXT_DETECTION = "TEXT_DETECTION"
    LOGOS = "LOGOS"

    __str__ = str.__str__


TypeImageExtractionCategoryOrStr: TypeAlias = Annotated[
    TypeImageExtractionCategory | str, open_enum_validator(TypeImageExtractionCategory)
]
