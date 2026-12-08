from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExceptionLevel(str, Enum):
    """The level of detail in error messages returned when invoking the gateway. If the value is DEBUG, granular
    exception messages are returned to help a user debug the gateway. If the value is omitted, a generic error message
    is returned to the end user."""

    DEBUG = "DEBUG"

    __str__ = str.__str__


ExceptionLevelOrStr: TypeAlias = Annotated[ExceptionLevel | str, open_enum_validator(ExceptionLevel)]
