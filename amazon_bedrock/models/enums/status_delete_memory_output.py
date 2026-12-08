from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteMemoryOutput(str, Enum):
    """The current status of the AgentCore Memory resource deletion."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"
    DELETING = "DELETING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StatusDeleteMemoryOutputOrStr: TypeAlias = Annotated[
    StatusDeleteMemoryOutput | str, open_enum_validator(StatusDeleteMemoryOutput)
]
