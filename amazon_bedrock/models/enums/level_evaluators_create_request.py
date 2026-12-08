from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LevelEvaluatorsCreateRequest(str, Enum):
    """The evaluation level that determines the scope of evaluation. Valid values are TOOL_CALL for individual tool
    invocations, TRACE for single request-response interactions, or SESSION for entire conversation sessions."""

    TOOL_CALL = "TOOL_CALL"
    TRACE = "TRACE"
    SESSION = "SESSION"

    __str__ = str.__str__


LevelEvaluatorsCreateRequestOrStr: TypeAlias = Annotated[
    LevelEvaluatorsCreateRequest | str, open_enum_validator(LevelEvaluatorsCreateRequest)
]
