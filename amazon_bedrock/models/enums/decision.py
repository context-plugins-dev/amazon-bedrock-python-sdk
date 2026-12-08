from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Decision(str, Enum):
    """The decision applied to the hook event. This field is present only for blocking Lambda targets."""

    ALLOW = "allow"
    DENY = "deny"

    __str__ = str.__str__


DecisionOrStr: TypeAlias = Annotated[Decision | str, open_enum_validator(Decision)]
