from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockAgentsApi(str, Enum):
    """The input type."""

    TEXT = "TEXT"
    RETURN_CONTROL = "RETURN_CONTROL"

    __str__ = str.__str__


TypeAmazonBedrockAgentsApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockAgentsApi | str, open_enum_validator(TypeAmazonBedrockAgentsApi)
]
