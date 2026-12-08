from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentStatusPrepareAgentResponse(str, Enum):
    """The status of the DRAFT version and whether it is ready for use."""

    CREATING = "CREATING"
    PREPARING = "PREPARING"
    PREPARED = "PREPARED"
    NOT_PREPARED = "NOT_PREPARED"
    DELETING = "DELETING"
    FAILED = "FAILED"
    VERSIONING = "VERSIONING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


AgentStatusPrepareAgentResponseOrStr: TypeAlias = Annotated[
    AgentStatusPrepareAgentResponse | str, open_enum_validator(AgentStatusPrepareAgentResponse)
]
