from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRedshiftQueryEngineConfiguration(str, Enum):
    """The type of query engine."""

    SERVERLESS = "SERVERLESS"
    PROVISIONED = "PROVISIONED"

    __str__ = str.__str__


TypeRedshiftQueryEngineConfigurationOrStr: TypeAlias = Annotated[
    TypeRedshiftQueryEngineConfiguration | str, open_enum_validator(TypeRedshiftQueryEngineConfiguration)
]
