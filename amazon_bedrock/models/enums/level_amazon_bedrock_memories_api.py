from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LevelAmazonBedrockMemoriesApi(str, Enum):
    """Level of detail for streamed content."""

    METADATA_ONLY = "METADATA_ONLY"
    FULL_CONTENT = "FULL_CONTENT"

    __str__ = str.__str__


LevelAmazonBedrockMemoriesApiOrStr: TypeAlias = Annotated[
    LevelAmazonBedrockMemoriesApi | str, open_enum_validator(LevelAmazonBedrockMemoriesApi)
]
