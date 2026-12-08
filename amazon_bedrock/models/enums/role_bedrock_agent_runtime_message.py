from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleBedrockAgentRuntimeMessage(str, Enum):
    """The message's role."""

    USER = "user"
    ASSISTANT = "assistant"

    __str__ = str.__str__


RoleBedrockAgentRuntimeMessageOrStr: TypeAlias = Annotated[
    RoleBedrockAgentRuntimeMessage | str, open_enum_validator(RoleBedrockAgentRuntimeMessage)
]
