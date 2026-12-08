from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGuardrailTrace(str, Enum):
    """The trace action details used with the Guardrail."""

    INTERVENED = "INTERVENED"
    NONE = "NONE"

    __str__ = str.__str__


ActionGuardrailTraceOrStr: TypeAlias = Annotated[ActionGuardrailTrace | str, open_enum_validator(ActionGuardrailTrace)]
