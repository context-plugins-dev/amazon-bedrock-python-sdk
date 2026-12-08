from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGuardrailPiiEntityConfig(str, Enum):
    """Configure guardrail action when the PII entity is detected."""

    BLOCK = "BLOCK"
    ANONYMIZE = "ANONYMIZE"
    NONE = "NONE"

    __str__ = str.__str__


ActionGuardrailPiiEntityConfigOrStr: TypeAlias = Annotated[
    ActionGuardrailPiiEntityConfig | str, open_enum_validator(ActionGuardrailPiiEntityConfig)
]
