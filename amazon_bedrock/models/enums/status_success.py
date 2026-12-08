from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSuccess(str, Enum):
    """The status of the tool execution."""

    SUCCESS = "success"
    ERROR = "error"

    __str__ = str.__str__


StatusSuccessOrStr: TypeAlias = Annotated[StatusSuccess | str, open_enum_validator(StatusSuccess)]
