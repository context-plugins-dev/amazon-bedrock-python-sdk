from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleAmazonBedrockOperationsApi(str, Enum):
    """The role of the message sender (e.g., user or assistant)."""

    USER = "user"
    ASSISTANT = "assistant"

    __str__ = str.__str__


RoleAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    RoleAmazonBedrockOperationsApi | str, open_enum_validator(RoleAmazonBedrockOperationsApi)
]
