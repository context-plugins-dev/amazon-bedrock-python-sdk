from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockMemoriesApi(str, Enum):
    """The type of override for the strategy configuration."""

    SEMANTIC_OVERRIDE = "SEMANTIC_OVERRIDE"
    SUMMARY_OVERRIDE = "SUMMARY_OVERRIDE"
    USER_PREFERENCE_OVERRIDE = "USER_PREFERENCE_OVERRIDE"
    SELF_MANAGED = "SELF_MANAGED"
    EPISODIC_OVERRIDE = "EPISODIC_OVERRIDE"

    __str__ = str.__str__


TypeAmazonBedrockMemoriesApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockMemoriesApi | str, open_enum_validator(TypeAmazonBedrockMemoriesApi)
]
