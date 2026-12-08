from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGuardrailRegex(str, Enum):
    """The action taken when a match to the regular expression is detected."""

    BLOCK = "BLOCK"
    ANONYMIZE = "ANONYMIZE"
    NONE = "NONE"

    __str__ = str.__str__


ActionGuardrailRegexOrStr: TypeAlias = Annotated[ActionGuardrailRegex | str, open_enum_validator(ActionGuardrailRegex)]
