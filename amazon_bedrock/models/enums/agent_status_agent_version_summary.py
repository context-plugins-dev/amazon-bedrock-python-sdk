from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentStatusAgentVersionSummary(str, Enum):
    """The status of the agent to which the version belongs."""

    CREATING = "CREATING"
    PREPARING = "PREPARING"
    PREPARED = "PREPARED"
    NOT_PREPARED = "NOT_PREPARED"
    DELETING = "DELETING"
    FAILED = "FAILED"
    VERSIONING = "VERSIONING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


AgentStatusAgentVersionSummaryOrStr: TypeAlias = Annotated[
    AgentStatusAgentVersionSummary | str, open_enum_validator(AgentStatusAgentVersionSummary)
]
