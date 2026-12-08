from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentCollaborationAgentsRequestInvokeInlineAgent(str, Enum):
    """Defines how the inline collaborator agent handles information across multiple collaborator agents to coordinate a
    final response. The inline collaborator agent can also be the supervisor."""

    SUPERVISOR = "SUPERVISOR"
    SUPERVISOR_ROUTER = "SUPERVISOR_ROUTER"
    DISABLED = "DISABLED"

    __str__ = str.__str__


AgentCollaborationAgentsRequestInvokeInlineAgentOrStr: TypeAlias = Annotated[
    AgentCollaborationAgentsRequestInvokeInlineAgent | str,
    open_enum_validator(AgentCollaborationAgentsRequestInvokeInlineAgent),
]
