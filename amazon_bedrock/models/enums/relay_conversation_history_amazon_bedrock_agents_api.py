from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RelayConversationHistoryAmazonBedrockAgentsApi(str, Enum):
    """A relay conversation history for the inline collaborator agent."""

    TO_COLLABORATOR = "TO_COLLABORATOR"
    DISABLED = "DISABLED"

    __str__ = str.__str__


RelayConversationHistoryAmazonBedrockAgentsApiOrStr: TypeAlias = Annotated[
    RelayConversationHistoryAmazonBedrockAgentsApi | str,
    open_enum_validator(RelayConversationHistoryAmazonBedrockAgentsApi),
]
