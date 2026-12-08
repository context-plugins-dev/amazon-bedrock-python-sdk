from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MemberRelation(str, Enum):
    """The logical relation between conditions. Valid values: AND – All conditions must match. OR – At least one
    condition must match."""

    AND = "AND"
    OR = "OR"

    __str__ = str.__str__


MemberRelationOrStr: TypeAlias = Annotated[MemberRelation | str, open_enum_validator(MemberRelation)]
