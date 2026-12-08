from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolTypeVariantBagima(str, Enum):
    """The updated protocol type for the gateway."""

    MCP = "MCP"

    __str__ = str.__str__


ProtocolTypeVariantBagimaOrStr: TypeAlias = Annotated[
    ProtocolTypeVariantBagima | str, open_enum_validator(ProtocolTypeVariantBagima)
]
