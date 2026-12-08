from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatorAmazonBedrockRulesApi(str, Enum):
    """The match operator. StringEquals requires an exact match. StringLike supports wildcard patterns using * and ?."""

    STRING_EQUALS = "StringEquals"
    STRING_LIKE = "StringLike"

    __str__ = str.__str__


OperatorAmazonBedrockRulesApiOrStr: TypeAlias = Annotated[
    OperatorAmazonBedrockRulesApi | str, open_enum_validator(OperatorAmazonBedrockRulesApi)
]
