from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncompatibleNodeType(str, Enum):
    """The node type of the incompatible node in the DoWhile loop. Some node types, like a condition node, aren't
    allowed in a DoWhile loop."""

    INPUT = "Input"
    CONDITION = "Condition"
    ITERATOR = "Iterator"
    COLLECTOR = "Collector"

    __str__ = str.__str__


IncompatibleNodeTypeOrStr: TypeAlias = Annotated[IncompatibleNodeType | str, open_enum_validator(IncompatibleNodeType)]
