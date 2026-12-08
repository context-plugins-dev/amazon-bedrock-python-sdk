from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParserModeModelInvocationInput(str, Enum):
    """Specifies whether to override the default parser Lambda function when parsing the raw foundation model output in
    the part of the agent sequence defined by the promptType."""

    DEFAULT = "DEFAULT"
    OVERRIDDEN = "OVERRIDDEN"

    __str__ = str.__str__


ParserModeModelInvocationInputOrStr: TypeAlias = Annotated[
    ParserModeModelInvocationInput | str, open_enum_validator(ParserModeModelInvocationInput)
]
