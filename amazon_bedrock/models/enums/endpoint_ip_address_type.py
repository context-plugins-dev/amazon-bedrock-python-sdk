from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointIpAddressType(str, Enum):
    """The IP address type for the resource configuration endpoint."""

    IPV4 = "IPV4"
    IPV6 = "IPV6"

    __str__ = str.__str__


EndpointIpAddressTypeOrStr: TypeAlias = Annotated[
    EndpointIpAddressType | str, open_enum_validator(EndpointIpAddressType)
]
