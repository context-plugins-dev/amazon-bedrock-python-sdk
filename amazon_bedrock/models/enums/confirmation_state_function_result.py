from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfirmationStateFunctionResult(str, Enum):
    """Contains the user confirmation information about the function that was called."""

    CONFIRM = "CONFIRM"
    DENY = "DENY"

    __str__ = str.__str__


ConfirmationStateFunctionResultOrStr: TypeAlias = Annotated[
    ConfirmationStateFunctionResult | str, open_enum_validator(ConfirmationStateFunctionResult)
]
