from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamStatusAutomationStreamUpdate(str, Enum):
    """The status of the automation stream."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StreamStatusAutomationStreamUpdateOrStr: TypeAlias = Annotated[
    StreamStatusAutomationStreamUpdate | str, open_enum_validator(StreamStatusAutomationStreamUpdate)
]
