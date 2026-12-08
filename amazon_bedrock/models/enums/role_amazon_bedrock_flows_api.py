from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleAmazonBedrockFlowsApi(str, Enum):
    """The role that the message belongs to."""

    USER = "user"
    ASSISTANT = "assistant"

    __str__ = str.__str__


RoleAmazonBedrockFlowsApiOrStr: TypeAlias = Annotated[
    RoleAmazonBedrockFlowsApi | str, open_enum_validator(RoleAmazonBedrockFlowsApi)
]
