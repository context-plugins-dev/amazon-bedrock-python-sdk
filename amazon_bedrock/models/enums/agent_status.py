from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentStatus(str, Enum):
    """The status of the agent and whether it is ready for use. The following statuses are possible: CREATING – The
    agent is being created. PREPARING – The agent is being prepared. PREPARED – The agent is prepared and ready to be
    invoked. NOT_PREPARED – The agent has been created but not yet prepared. FAILED – The agent API operation failed.
    UPDATING – The agent is being updated. DELETING – The agent is being deleted."""

    CREATING = "CREATING"
    PREPARING = "PREPARING"
    PREPARED = "PREPARED"
    NOT_PREPARED = "NOT_PREPARED"
    DELETING = "DELETING"
    FAILED = "FAILED"
    VERSIONING = "VERSIONING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


AgentStatusOrStr: TypeAlias = Annotated[AgentStatus | str, open_enum_validator(AgentStatus)]
