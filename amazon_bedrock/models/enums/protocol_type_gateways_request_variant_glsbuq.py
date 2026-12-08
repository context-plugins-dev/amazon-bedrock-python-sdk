from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolTypeGatewaysRequestVariantGlsbuq(str, Enum):
    """The protocol type for the gateway."""

    MCP = "MCP"

    __str__ = str.__str__


ProtocolTypeGatewaysRequestVariantGlsbuqOrStr: TypeAlias = Annotated[
    ProtocolTypeGatewaysRequestVariantGlsbuq | str, open_enum_validator(ProtocolTypeGatewaysRequestVariantGlsbuq)
]
