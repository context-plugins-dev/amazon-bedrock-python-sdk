from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeModelInvocationInput(str, Enum):
    """The step in the agent sequence."""

    PRE_PROCESSING = "PRE_PROCESSING"
    ORCHESTRATION = "ORCHESTRATION"
    KNOWLEDGE_BASE_RESPONSE_GENERATION = "KNOWLEDGE_BASE_RESPONSE_GENERATION"
    POST_PROCESSING = "POST_PROCESSING"
    ROUTING_CLASSIFIER = "ROUTING_CLASSIFIER"

    __str__ = str.__str__


TypeModelInvocationInputOrStr: TypeAlias = Annotated[
    TypeModelInvocationInput | str, open_enum_validator(TypeModelInvocationInput)
]
