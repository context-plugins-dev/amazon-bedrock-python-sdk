from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGuardrailPiiEntityFilter(str, Enum):
    """The PII entity filter action."""

    ANONYMIZED = "ANONYMIZED"
    BLOCKED = "BLOCKED"
    NONE = "NONE"

    __str__ = str.__str__


ActionGuardrailPiiEntityFilterOrStr: TypeAlias = Annotated[
    ActionGuardrailPiiEntityFilter | str, open_enum_validator(ActionGuardrailPiiEntityFilter)
]
