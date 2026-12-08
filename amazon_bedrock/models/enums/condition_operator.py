from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConditionOperator(str, Enum):
    """The logical operator for combining users and groups within this condition. Valid values: AND – Both a user match
    and a group match are required. OR – Either a user match or a group match is sufficient."""

    AND = "AND"
    OR = "OR"

    __str__ = str.__str__


ConditionOperatorOrStr: TypeAlias = Annotated[ConditionOperator | str, open_enum_validator(ConditionOperator)]
