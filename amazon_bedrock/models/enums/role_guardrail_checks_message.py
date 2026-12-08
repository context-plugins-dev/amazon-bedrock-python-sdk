from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleGuardrailChecksMessage(str, Enum):
    """The role of the message sender."""

    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"

    __str__ = str.__str__


RoleGuardrailChecksMessageOrStr: TypeAlias = Annotated[
    RoleGuardrailChecksMessage | str, open_enum_validator(RoleGuardrailChecksMessage)
]
