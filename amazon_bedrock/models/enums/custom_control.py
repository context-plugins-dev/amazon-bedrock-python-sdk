from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomControl(str, Enum):
    """To return the action group invocation results directly in the InvokeAgent response, specify RETURN_CONTROL."""

    RETURN_CONTROL = "RETURN_CONTROL"

    __str__ = str.__str__


CustomControlOrStr: TypeAlias = Annotated[CustomControl | str, open_enum_validator(CustomControl)]
