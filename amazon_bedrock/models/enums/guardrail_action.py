from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GuardrailAction(str, Enum):
    """Specifies if there is a guardrail intervention in the response."""

    INTERVENED = "INTERVENED"
    NONE = "NONE"

    __str__ = str.__str__


GuardrailActionOrStr: TypeAlias = Annotated[GuardrailAction | str, open_enum_validator(GuardrailAction)]
