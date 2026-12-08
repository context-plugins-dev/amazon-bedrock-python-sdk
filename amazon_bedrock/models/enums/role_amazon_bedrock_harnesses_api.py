from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleAmazonBedrockHarnessesApi(str, Enum):
    """The role of the message sender."""

    USER = "user"
    ASSISTANT = "assistant"

    __str__ = str.__str__


RoleAmazonBedrockHarnessesApiOrStr: TypeAlias = Annotated[
    RoleAmazonBedrockHarnessesApi | str, open_enum_validator(RoleAmazonBedrockHarnessesApi)
]
