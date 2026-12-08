from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGuardrailRegexFilter(str, Enum):
    """The region filter action."""

    ANONYMIZED = "ANONYMIZED"
    BLOCKED = "BLOCKED"
    NONE = "NONE"

    __str__ = str.__str__


ActionGuardrailRegexFilterOrStr: TypeAlias = Annotated[
    ActionGuardrailRegexFilter | str, open_enum_validator(ActionGuardrailRegexFilter)
]
