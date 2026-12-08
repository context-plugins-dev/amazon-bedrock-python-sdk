from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamStatus(str, Enum):
    """The current status of the automation stream. This indicates whether the stream is available for use. Possible
    values include ACTIVE, CONNECTING, and DISCONNECTED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StreamStatusOrStr: TypeAlias = Annotated[StreamStatus | str, open_enum_validator(StreamStatus)]
