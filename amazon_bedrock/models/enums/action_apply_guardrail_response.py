from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionApplyGuardrailResponse(str, Enum):
    """The action taken in the response from the guardrail."""

    NONE = "NONE"
    GUARDRAIL_INTERVENED = "GUARDRAIL_INTERVENED"

    __str__ = str.__str__


ActionApplyGuardrailResponseOrStr: TypeAlias = Annotated[
    ActionApplyGuardrailResponse | str, open_enum_validator(ActionApplyGuardrailResponse)
]
