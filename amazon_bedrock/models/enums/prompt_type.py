from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PromptType(str, Enum):
    """The step in the agent sequence that this prompt configuration applies to."""

    PRE_PROCESSING = "PRE_PROCESSING"
    ORCHESTRATION = "ORCHESTRATION"
    POST_PROCESSING = "POST_PROCESSING"
    KNOWLEDGE_BASE_RESPONSE_GENERATION = "KNOWLEDGE_BASE_RESPONSE_GENERATION"
    MEMORY_SUMMARIZATION = "MEMORY_SUMMARIZATION"

    __str__ = str.__str__


PromptTypeOrStr: TypeAlias = Annotated[PromptType | str, open_enum_validator(PromptType)]
