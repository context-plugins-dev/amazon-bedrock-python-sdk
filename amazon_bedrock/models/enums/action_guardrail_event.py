from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGuardrailEvent(str, Enum):
    """The guardrail action."""

    INTERVENED = "INTERVENED"
    NONE = "NONE"

    __str__ = str.__str__


ActionGuardrailEventOrStr: TypeAlias = Annotated[ActionGuardrailEvent | str, open_enum_validator(ActionGuardrailEvent)]
