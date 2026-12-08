from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkMode(str, Enum):
    """The network mode for the browser. This field specifies how the browser connects to the network."""

    PUBLIC = "PUBLIC"
    VPC = "VPC"

    __str__ = str.__str__


NetworkModeOrStr: TypeAlias = Annotated[NetworkMode | str, open_enum_validator(NetworkMode)]
