from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockPromptRoutersApi(str, Enum):
    """The router's type."""

    CUSTOM = "custom"
    DEFAULT = "default"

    __str__ = str.__str__


TypeAmazonBedrockPromptRoutersApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockPromptRoutersApi | str, open_enum_validator(TypeAmazonBedrockPromptRoutersApi)
]
