from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFlowTraceNodeInputExecutionChainItem(str, Enum):
    """The type of execution chain item. Supported values are Iterator and Loop."""

    ITERATOR = "Iterator"
    LOOP = "Loop"

    __str__ = str.__str__


TypeFlowTraceNodeInputExecutionChainItemOrStr: TypeAlias = Annotated[
    TypeFlowTraceNodeInputExecutionChainItem | str, open_enum_validator(TypeFlowTraceNodeInputExecutionChainItem)
]
