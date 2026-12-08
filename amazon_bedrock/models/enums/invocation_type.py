from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InvocationType(str, Enum):
    """Specifies whether the agent is invoking an action group or a knowledge base."""

    ACTION_GROUP = "ACTION_GROUP"
    KNOWLEDGE_BASE = "KNOWLEDGE_BASE"
    FINISH = "FINISH"
    ACTION_GROUP_CODE_INTERPRETER = "ACTION_GROUP_CODE_INTERPRETER"
    AGENT_COLLABORATOR = "AGENT_COLLABORATOR"

    __str__ = str.__str__


InvocationTypeOrStr: TypeAlias = Annotated[InvocationType | str, open_enum_validator(InvocationType)]
