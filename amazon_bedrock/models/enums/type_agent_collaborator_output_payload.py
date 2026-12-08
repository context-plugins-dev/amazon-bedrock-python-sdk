from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAgentCollaboratorOutputPayload(str, Enum):
    """The type of output."""

    TEXT = "TEXT"
    RETURN_CONTROL = "RETURN_CONTROL"

    __str__ = str.__str__


TypeAgentCollaboratorOutputPayloadOrStr: TypeAlias = Annotated[
    TypeAgentCollaboratorOutputPayload | str, open_enum_validator(TypeAgentCollaboratorOutputPayload)
]
