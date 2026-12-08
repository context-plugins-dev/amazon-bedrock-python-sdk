from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Runtime(str, Enum):
    """The runtime environment to use for code execution. If not specified, defaults to deno for JavaScript and
    TypeScript."""

    NODEJS = "nodejs"
    DENO = "deno"
    PYTHON = "python"

    __str__ = str.__str__


RuntimeOrStr: TypeAlias = Annotated[Runtime | str, open_enum_validator(Runtime)]
