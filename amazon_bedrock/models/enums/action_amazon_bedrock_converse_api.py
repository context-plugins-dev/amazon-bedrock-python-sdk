from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAmazonBedrockConverseApi(str, Enum):
    """The guardrail action."""

    BLOCKED = "BLOCKED"
    NONE = "NONE"

    __str__ = str.__str__


ActionAmazonBedrockConverseApiOrStr: TypeAlias = Annotated[
    ActionAmazonBedrockConverseApi | str, open_enum_validator(ActionAmazonBedrockConverseApi)
]
