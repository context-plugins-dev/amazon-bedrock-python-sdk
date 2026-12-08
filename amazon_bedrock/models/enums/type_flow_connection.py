from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFlowConnection(str, Enum):
    """Whether the source node that the connection begins from is a condition node (Conditional) or not (Data)."""

    DATA = "Data"
    CONDITIONAL = "Conditional"

    __str__ = str.__str__


TypeFlowConnectionOrStr: TypeAlias = Annotated[TypeFlowConnection | str, open_enum_validator(TypeFlowConnection)]
