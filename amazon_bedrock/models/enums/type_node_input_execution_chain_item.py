from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeNodeInputExecutionChainItem(str, Enum):
    """The type of execution chain item. Supported values are Iterator and Loop."""

    ITERATOR = "Iterator"
    LOOP = "Loop"

    __str__ = str.__str__


TypeNodeInputExecutionChainItemOrStr: TypeAlias = Annotated[
    TypeNodeInputExecutionChainItem | str, open_enum_validator(TypeNodeInputExecutionChainItem)
]
