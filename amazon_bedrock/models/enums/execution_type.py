from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionType(str, Enum):
    """How fulfillment of the action is handled. For more information, see Handling fulfillment of the action."""

    LAMBDA = "LAMBDA"
    RETURN_CONTROL = "RETURN_CONTROL"

    __str__ = str.__str__


ExecutionTypeOrStr: TypeAlias = Annotated[ExecutionType | str, open_enum_validator(ExecutionType)]
