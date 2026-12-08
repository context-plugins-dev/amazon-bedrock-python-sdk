from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServerProtocol(str, Enum):
    """The server protocol for the agent runtime. This field specifies which protocol the agent runtime uses to
    communicate with clients."""

    MCP = "MCP"
    HTTP = "HTTP"
    A2_A = "A2A"
    AGUI = "AGUI"

    __str__ = str.__str__


ServerProtocolOrStr: TypeAlias = Annotated[ServerProtocol | str, open_enum_validator(ServerProtocol)]
