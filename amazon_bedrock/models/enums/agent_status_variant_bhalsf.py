from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentStatusVariantBhalsf(str, Enum):
    """The status of the agent."""

    CREATING = "CREATING"
    PREPARING = "PREPARING"
    PREPARED = "PREPARED"
    NOT_PREPARED = "NOT_PREPARED"
    DELETING = "DELETING"
    FAILED = "FAILED"
    VERSIONING = "VERSIONING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


AgentStatusVariantBhalsfOrStr: TypeAlias = Annotated[
    AgentStatusVariantBhalsf | str, open_enum_validator(AgentStatusVariantBhalsf)
]
