from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleAmazonBedrockEventsApi(str, Enum):
    """The role of the participant in the conversation (for example, "user" or "assistant")."""

    ASSISTANT = "ASSISTANT"
    USER = "USER"
    TOOL = "TOOL"
    OTHER = "OTHER"

    __str__ = str.__str__


RoleAmazonBedrockEventsApiOrStr: TypeAlias = Annotated[
    RoleAmazonBedrockEventsApi | str, open_enum_validator(RoleAmazonBedrockEventsApi)
]
