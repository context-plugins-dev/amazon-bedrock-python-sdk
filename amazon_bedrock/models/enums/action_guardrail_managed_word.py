from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGuardrailManagedWord(str, Enum):
    """The action for the managed word."""

    BLOCKED = "BLOCKED"
    NONE = "NONE"

    __str__ = str.__str__


ActionGuardrailManagedWordOrStr: TypeAlias = Annotated[
    ActionGuardrailManagedWord | str, open_enum_validator(ActionGuardrailManagedWord)
]
