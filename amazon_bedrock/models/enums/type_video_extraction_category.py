from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVideoExtractionCategory(str, Enum):
    CONTENT_MODERATION = "CONTENT_MODERATION"
    TEXT_DETECTION = "TEXT_DETECTION"
    TRANSCRIPT = "TRANSCRIPT"
    LOGOS = "LOGOS"

    __str__ = str.__str__


TypeVideoExtractionCategoryOrStr: TypeAlias = Annotated[
    TypeVideoExtractionCategory | str, open_enum_validator(TypeVideoExtractionCategory)
]
