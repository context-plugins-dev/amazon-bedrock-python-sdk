from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTerminated(str, Enum):
    """The current status of the code interpreter session. Possible values include ACTIVE, STOPPING, and STOPPED."""

    READY = "READY"
    TERMINATED = "TERMINATED"

    __str__ = str.__str__


StatusTerminatedOrStr: TypeAlias = Annotated[StatusTerminated | str, open_enum_validator(StatusTerminated)]
