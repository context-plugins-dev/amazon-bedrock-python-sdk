from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolTypeGatewaySummary(str, Enum):
    """The protocol type used by the gateway."""

    MCP = "MCP"

    __str__ = str.__str__


ProtocolTypeGatewaySummaryOrStr: TypeAlias = Annotated[
    ProtocolTypeGatewaySummary | str, open_enum_validator(ProtocolTypeGatewaySummary)
]
