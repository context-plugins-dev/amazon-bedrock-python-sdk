from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolType(str, Enum):
    """The protocol type of the gateway."""

    MCP = "MCP"

    __str__ = str.__str__


ProtocolTypeOrStr: TypeAlias = Annotated[ProtocolType | str, open_enum_validator(ProtocolType)]
