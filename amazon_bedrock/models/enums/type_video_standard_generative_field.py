from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVideoStandardGenerativeField(str, Enum):
    VIDEO_SUMMARY = "VIDEO_SUMMARY"
    IAB = "IAB"
    CHAPTER_SUMMARY = "CHAPTER_SUMMARY"

    __str__ = str.__str__


TypeVideoStandardGenerativeFieldOrStr: TypeAlias = Annotated[
    TypeVideoStandardGenerativeField | str, open_enum_validator(TypeVideoStandardGenerativeField)
]
