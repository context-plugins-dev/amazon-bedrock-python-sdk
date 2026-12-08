from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentStatusDeleteAgentVersionResponse(str, Enum):
    """The status of the agent version."""

    CREATING = "CREATING"
    PREPARING = "PREPARING"
    PREPARED = "PREPARED"
    NOT_PREPARED = "NOT_PREPARED"
    DELETING = "DELETING"
    FAILED = "FAILED"
    VERSIONING = "VERSIONING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


AgentStatusDeleteAgentVersionResponseOrStr: TypeAlias = Annotated[
    AgentStatusDeleteAgentVersionResponse | str, open_enum_validator(AgentStatusDeleteAgentVersionResponse)
]
