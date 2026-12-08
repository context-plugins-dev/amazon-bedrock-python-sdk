from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFlowAliasConcurrencyConfiguration(str, Enum):
    """The type of concurrency to use for parallel node execution. Specify one of the following options: Automatic -
    Amazon Bedrock determines which nodes can be executed in parallel based on the flow definition and its dependencies.
    Manual - You specify which nodes can be executed in parallel."""

    AUTOMATIC = "Automatic"
    MANUAL = "Manual"

    __str__ = str.__str__


TypeFlowAliasConcurrencyConfigurationOrStr: TypeAlias = Annotated[
    TypeFlowAliasConcurrencyConfiguration | str, open_enum_validator(TypeFlowAliasConcurrencyConfiguration)
]
