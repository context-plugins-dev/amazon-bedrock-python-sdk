from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentCollaboration(str, Enum):
    """The agent's collaboration settings."""

    SUPERVISOR = "SUPERVISOR"
    SUPERVISOR_ROUTER = "SUPERVISOR_ROUTER"
    DISABLED = "DISABLED"

    __str__ = str.__str__


AgentCollaborationOrStr: TypeAlias = Annotated[AgentCollaboration | str, open_enum_validator(AgentCollaboration)]
