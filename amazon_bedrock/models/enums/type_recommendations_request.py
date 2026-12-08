from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRecommendationsRequest(str, Enum):
    """The type of recommendation to generate. Valid values are SYSTEM_PROMPT_RECOMMENDATION for system prompt
    optimization or TOOL_DESCRIPTION_RECOMMENDATION for tool description optimization."""

    SYSTEM_PROMPT_RECOMMENDATION = "SYSTEM_PROMPT_RECOMMENDATION"
    TOOL_DESCRIPTION_RECOMMENDATION = "TOOL_DESCRIPTION_RECOMMENDATION"

    __str__ = str.__str__


TypeRecommendationsRequestOrStr: TypeAlias = Annotated[
    TypeRecommendationsRequest | str, open_enum_validator(TypeRecommendationsRequest)
]
