from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolTypeCreateGatewayTargetResponse(str, Enum):
    """The protocol type of the created gateway target."""

    MCP = "MCP"
    HTTP = "HTTP"

    __str__ = str.__str__


ProtocolTypeCreateGatewayTargetResponseOrStr: TypeAlias = Annotated[
    ProtocolTypeCreateGatewayTargetResponse | str, open_enum_validator(ProtocolTypeCreateGatewayTargetResponse)
]
