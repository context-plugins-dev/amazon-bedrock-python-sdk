from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeBedrockAgentcoreContentBlock(str, Enum):
    """The type of content in the block."""

    TEXT = "text"
    IMAGE = "image"
    RESOURCE = "resource"
    RESOURCE_LINK = "resource_link"

    __str__ = str.__str__


TypeBedrockAgentcoreContentBlockOrStr: TypeAlias = Annotated[
    TypeBedrockAgentcoreContentBlock | str, open_enum_validator(TypeBedrockAgentcoreContentBlock)
]
