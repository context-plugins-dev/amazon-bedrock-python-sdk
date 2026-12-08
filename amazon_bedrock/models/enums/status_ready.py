from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReady(str, Enum):
    """The current status of the browser session. Possible values include ACTIVE, STOPPING, and STOPPED."""

    READY = "READY"
    TERMINATED = "TERMINATED"

    __str__ = str.__str__


StatusReadyOrStr: TypeAlias = Annotated[StatusReady | str, open_enum_validator(StatusReady)]
