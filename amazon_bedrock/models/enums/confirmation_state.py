from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfirmationState(str, Enum):
    """Controls the API operations or functions to invoke based on the user confirmation."""

    CONFIRM = "CONFIRM"
    DENY = "DENY"

    __str__ = str.__str__


ConfirmationStateOrStr: TypeAlias = Annotated[ConfirmationState | str, open_enum_validator(ConfirmationState)]
