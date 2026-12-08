from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RelayConversationHistory(str, Enum):
    """The collaborator's relay conversation history."""

    TO_COLLABORATOR = "TO_COLLABORATOR"
    DISABLED = "DISABLED"

    __str__ = str.__str__


RelayConversationHistoryOrStr: TypeAlias = Annotated[
    RelayConversationHistory | str, open_enum_validator(RelayConversationHistory)
]
