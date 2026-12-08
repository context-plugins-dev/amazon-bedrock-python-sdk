from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeImageStandardGenerativeField(str, Enum):
    IMAGE_SUMMARY = "IMAGE_SUMMARY"
    IAB = "IAB"

    __str__ = str.__str__


TypeImageStandardGenerativeFieldOrStr: TypeAlias = Annotated[
    TypeImageStandardGenerativeField | str, open_enum_validator(TypeImageStandardGenerativeField)
]
