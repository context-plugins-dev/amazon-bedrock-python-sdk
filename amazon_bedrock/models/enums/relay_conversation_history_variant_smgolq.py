from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RelayConversationHistoryVariantSmgolq(str, Enum):
    """A relay conversation history for the collaborator."""

    TO_COLLABORATOR = "TO_COLLABORATOR"
    DISABLED = "DISABLED"

    __str__ = str.__str__


RelayConversationHistoryVariantSmgolqOrStr: TypeAlias = Annotated[
    RelayConversationHistoryVariantSmgolq | str, open_enum_validator(RelayConversationHistoryVariantSmgolq)
]
