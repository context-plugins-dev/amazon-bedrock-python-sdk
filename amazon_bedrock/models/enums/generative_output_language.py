from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GenerativeOutputLanguage(str, Enum):
    DEFAULT = "DEFAULT"
    EN = "EN"

    __str__ = str.__str__


GenerativeOutputLanguageOrStr: TypeAlias = Annotated[
    GenerativeOutputLanguage | str, open_enum_validator(GenerativeOutputLanguage)
]
