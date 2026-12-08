from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PromptCreationModeModelInvocationInput(str, Enum):
    """Specifies whether the default prompt template was OVERRIDDEN. If it was, the basePromptTemplate that was set in
    the PromptOverrideConfiguration object when the agent was created or updated is used instead."""

    DEFAULT = "DEFAULT"
    OVERRIDDEN = "OVERRIDDEN"

    __str__ = str.__str__


PromptCreationModeModelInvocationInputOrStr: TypeAlias = Annotated[
    PromptCreationModeModelInvocationInput | str, open_enum_validator(PromptCreationModeModelInvocationInput)
]
