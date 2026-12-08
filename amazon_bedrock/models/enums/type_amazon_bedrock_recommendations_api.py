from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockRecommendationsApi(str, Enum):
    """The type of recommendation."""

    SYSTEM_PROMPT_RECOMMENDATION = "SYSTEM_PROMPT_RECOMMENDATION"
    TOOL_DESCRIPTION_RECOMMENDATION = "TOOL_DESCRIPTION_RECOMMENDATION"

    __str__ = str.__str__


TypeAmazonBedrockRecommendationsApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockRecommendationsApi | str, open_enum_validator(TypeAmazonBedrockRecommendationsApi)
]
