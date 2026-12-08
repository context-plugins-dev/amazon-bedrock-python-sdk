from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGuardrailCustomWord(str, Enum):
    """The action for the custom word."""

    BLOCKED = "BLOCKED"
    NONE = "NONE"

    __str__ = str.__str__


ActionGuardrailCustomWordOrStr: TypeAlias = Annotated[
    ActionGuardrailCustomWord | str, open_enum_validator(ActionGuardrailCustomWord)
]
