from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolTypeGetGatewayTargetResponse(str, Enum):
    """The protocol type of the gateway target."""

    MCP = "MCP"
    HTTP = "HTTP"

    __str__ = str.__str__


ProtocolTypeGetGatewayTargetResponseOrStr: TypeAlias = Annotated[
    ProtocolTypeGetGatewayTargetResponse | str, open_enum_validator(ProtocolTypeGetGatewayTargetResponse)
]
