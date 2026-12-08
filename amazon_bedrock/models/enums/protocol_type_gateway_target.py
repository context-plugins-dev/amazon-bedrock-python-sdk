from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolTypeGatewayTarget(str, Enum):
    """The protocol type of the gateway target."""

    MCP = "MCP"
    HTTP = "HTTP"

    __str__ = str.__str__


ProtocolTypeGatewayTargetOrStr: TypeAlias = Annotated[
    ProtocolTypeGatewayTarget | str, open_enum_validator(ProtocolTypeGatewayTarget)
]
