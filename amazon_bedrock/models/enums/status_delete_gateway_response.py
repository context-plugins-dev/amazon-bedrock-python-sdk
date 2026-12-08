from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteGatewayResponse(str, Enum):
    """The current status of the gateway deletion."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    UPDATE_UNSUCCESSFUL = "UPDATE_UNSUCCESSFUL"
    DELETING = "DELETING"
    READY = "READY"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusDeleteGatewayResponseOrStr: TypeAlias = Annotated[
    StatusDeleteGatewayResponse | str, open_enum_validator(StatusDeleteGatewayResponse)
]
