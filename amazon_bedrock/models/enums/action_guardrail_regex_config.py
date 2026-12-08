from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGuardrailRegexConfig(str, Enum):
    """The guardrail action to configure when matching regular expression is detected."""

    BLOCK = "BLOCK"
    ANONYMIZE = "ANONYMIZE"
    NONE = "NONE"

    __str__ = str.__str__


ActionGuardrailRegexConfigOrStr: TypeAlias = Annotated[
    ActionGuardrailRegexConfig | str, open_enum_validator(ActionGuardrailRegexConfig)
]
