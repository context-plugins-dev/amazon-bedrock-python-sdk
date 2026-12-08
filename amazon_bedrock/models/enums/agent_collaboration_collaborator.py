from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentCollaborationCollaborator(str, Enum):
    """Defines how the inline supervisor agent handles information across multiple collaborator agents to coordinate a
    final response."""

    SUPERVISOR = "SUPERVISOR"
    SUPERVISOR_ROUTER = "SUPERVISOR_ROUTER"
    DISABLED = "DISABLED"

    __str__ = str.__str__


AgentCollaborationCollaboratorOrStr: TypeAlias = Annotated[
    AgentCollaborationCollaborator | str, open_enum_validator(AgentCollaborationCollaborator)
]
