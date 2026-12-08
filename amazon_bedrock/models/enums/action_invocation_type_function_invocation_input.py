from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionInvocationTypeFunctionInvocationInput(str, Enum):
    """Contains information about the function to invoke,"""

    RESULT = "RESULT"
    USER_CONFIRMATION = "USER_CONFIRMATION"
    USER_CONFIRMATION_AND_RESULT = "USER_CONFIRMATION_AND_RESULT"

    __str__ = str.__str__


ActionInvocationTypeFunctionInvocationInputOrStr: TypeAlias = Annotated[
    ActionInvocationTypeFunctionInvocationInput | str, open_enum_validator(ActionInvocationTypeFunctionInvocationInput)
]
