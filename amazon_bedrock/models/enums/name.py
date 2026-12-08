from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Name(str, Enum):
    """The name of the code interpreter to invoke."""

    EXECUTE_CODE = "executeCode"
    EXECUTE_COMMAND = "executeCommand"
    READ_FILES = "readFiles"
    LIST_FILES = "listFiles"
    REMOVE_FILES = "removeFiles"
    WRITE_FILES = "writeFiles"
    START_COMMAND_EXECUTION = "startCommandExecution"
    GET_TASK = "getTask"
    STOP_TASK = "stopTask"

    __str__ = str.__str__


NameOrStr: TypeAlias = Annotated[Name | str, open_enum_validator(Name)]
