from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleAmazonBedrockConverseApi(str, Enum):
    """The role that the message plays in the message."""

    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"

    __str__ = str.__str__


RoleAmazonBedrockConverseApiOrStr: TypeAlias = Annotated[
    RoleAmazonBedrockConverseApi | str, open_enum_validator(RoleAmazonBedrockConverseApi)
]
