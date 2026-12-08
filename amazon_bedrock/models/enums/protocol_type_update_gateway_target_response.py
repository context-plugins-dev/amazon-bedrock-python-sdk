from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolTypeUpdateGatewayTargetResponse(str, Enum):
    """The protocol type of the updated gateway target."""

    MCP = "MCP"
    HTTP = "HTTP"

    __str__ = str.__str__


ProtocolTypeUpdateGatewayTargetResponseOrStr: TypeAlias = Annotated[
    ProtocolTypeUpdateGatewayTargetResponse | str, open_enum_validator(ProtocolTypeUpdateGatewayTargetResponse)
]
