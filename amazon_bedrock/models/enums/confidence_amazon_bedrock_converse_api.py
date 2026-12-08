from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfidenceAmazonBedrockConverseApi(str, Enum):
    """The guardrail confidence."""

    NONE = "NONE"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


ConfidenceAmazonBedrockConverseApiOrStr: TypeAlias = Annotated[
    ConfidenceAmazonBedrockConverseApi | str, open_enum_validator(ConfidenceAmazonBedrockConverseApi)
]
