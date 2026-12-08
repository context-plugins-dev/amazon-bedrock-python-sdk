from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageType(str, Enum):
    """The type of message (e.g., INFO, WARNING, ERROR) indicating its severity and purpose."""

    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"

    __str__ = str.__str__


MessageTypeOrStr: TypeAlias = Annotated[MessageType | str, open_enum_validator(MessageType)]
