from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LanguageToolArguments(str, Enum):
    """The programming language of the code to execute. This tells the code interpreter which language runtime to use
    for execution."""

    PYTHON = "python"
    JAVASCRIPT = "javascript"
    TYPESCRIPT = "typescript"

    __str__ = str.__str__


LanguageToolArgumentsOrStr: TypeAlias = Annotated[
    LanguageToolArguments | str, open_enum_validator(LanguageToolArguments)
]
