from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryAmazonBedrockOperationsApi(str, Enum):
    """The content filter category to evaluate."""

    VIOLENCE = "VIOLENCE"
    HATE = "HATE"
    SEXUAL = "SEXUAL"
    MISCONDUCT = "MISCONDUCT"
    INSULTS = "INSULTS"

    __str__ = str.__str__


CategoryAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    CategoryAmazonBedrockOperationsApi | str, open_enum_validator(CategoryAmazonBedrockOperationsApi)
]
