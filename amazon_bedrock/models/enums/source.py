from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source(str, Enum):
    """Specifies what output is prompting the agent to reprompt the input."""

    ACTION_GROUP = "ACTION_GROUP"
    KNOWLEDGE_BASE = "KNOWLEDGE_BASE"
    PARSER = "PARSER"

    __str__ = str.__str__


SourceOrStr: TypeAlias = Annotated[Source | str, open_enum_validator(Source)]
