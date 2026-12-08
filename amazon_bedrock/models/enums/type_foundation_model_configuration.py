from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFoundationModelConfiguration(str, Enum):
    """The type of foundation model configuration."""

    BEDROCK_FOUNDATION_MODEL = "BEDROCK_FOUNDATION_MODEL"
    MANTLE_FOUNDATION_MODEL = "MANTLE_FOUNDATION_MODEL"

    __str__ = str.__str__


TypeFoundationModelConfigurationOrStr: TypeAlias = Annotated[
    TypeFoundationModelConfiguration | str, open_enum_validator(TypeFoundationModelConfiguration)
]
