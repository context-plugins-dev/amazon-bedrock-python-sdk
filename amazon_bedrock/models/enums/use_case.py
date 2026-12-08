from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UseCase(str, Enum):
    """Specifies how the source files will be used by the code interpreter."""

    CODE_INTERPRETER = "CODE_INTERPRETER"
    CHAT = "CHAT"

    __str__ = str.__str__


UseCaseOrStr: TypeAlias = Annotated[UseCase | str, open_enum_validator(UseCase)]
