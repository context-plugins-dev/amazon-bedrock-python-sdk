from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentAliasStatus(str, Enum):
    """The status of the alias of the agent and whether it is ready for use. The following statuses are possible:
    CREATING – The agent alias is being created. PREPARED – The agent alias is finished being created or updated and is
    ready to be invoked. FAILED – The agent alias API operation failed. UPDATING – The agent alias is being updated.
    DELETING – The agent alias is being deleted. DISSOCIATED - The agent alias has no version associated with it."""

    CREATING = "CREATING"
    PREPARED = "PREPARED"
    FAILED = "FAILED"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    DISSOCIATED = "DISSOCIATED"

    __str__ = str.__str__


AgentAliasStatusOrStr: TypeAlias = Annotated[AgentAliasStatus | str, open_enum_validator(AgentAliasStatus)]
