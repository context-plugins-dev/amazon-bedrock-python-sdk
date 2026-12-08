from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockConverseApi(str, Enum):
    """The guardrail type."""

    INSULTS = "INSULTS"
    HATE = "HATE"
    SEXUAL = "SEXUAL"
    VIOLENCE = "VIOLENCE"
    MISCONDUCT = "MISCONDUCT"
    PROMPT_ATTACK = "PROMPT_ATTACK"

    __str__ = str.__str__


TypeAmazonBedrockConverseApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockConverseApi | str, open_enum_validator(TypeAmazonBedrockConverseApi)
]
