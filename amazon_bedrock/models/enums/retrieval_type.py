from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RetrievalType(str, Enum):
    """The type of retrieval source."""

    BEDROCK_KNOWLEDGE_BASE = "BedrockKnowledgeBase"
    BEDROCK_AGENT_CORE_MEMORY = "BedrockAgentCoreMemory"

    __str__ = str.__str__


RetrievalTypeOrStr: TypeAlias = Annotated[RetrievalType | str, open_enum_validator(RetrievalType)]
