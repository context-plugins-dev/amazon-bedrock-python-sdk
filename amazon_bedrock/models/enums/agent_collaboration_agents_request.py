from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentCollaborationAgentsRequest(str, Enum):
    """The agent's collaboration role."""

    SUPERVISOR = "SUPERVISOR"
    SUPERVISOR_ROUTER = "SUPERVISOR_ROUTER"
    DISABLED = "DISABLED"

    __str__ = str.__str__


AgentCollaborationAgentsRequestOrStr: TypeAlias = Annotated[
    AgentCollaborationAgentsRequest | str, open_enum_validator(AgentCollaborationAgentsRequest)
]
