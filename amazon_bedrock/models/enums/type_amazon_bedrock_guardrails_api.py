from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockGuardrailsApi(str, Enum):
    """Specifies to deny the topic."""

    DENY = "DENY"

    __str__ = str.__str__


TypeAmazonBedrockGuardrailsApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockGuardrailsApi | str, open_enum_validator(TypeAmazonBedrockGuardrailsApi)
]
