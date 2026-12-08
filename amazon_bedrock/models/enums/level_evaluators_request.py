from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LevelEvaluatorsRequest(str, Enum):
    """The updated evaluation level (TOOL_CALL, TRACE, or SESSION) that determines the scope of evaluation."""

    TOOL_CALL = "TOOL_CALL"
    TRACE = "TRACE"
    SESSION = "SESSION"

    __str__ = str.__str__


LevelEvaluatorsRequestOrStr: TypeAlias = Annotated[
    LevelEvaluatorsRequest | str, open_enum_validator(LevelEvaluatorsRequest)
]
