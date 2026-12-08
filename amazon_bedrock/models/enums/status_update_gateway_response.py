from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateGatewayResponse(str, Enum):
    """The current status of the updated gateway."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    UPDATE_UNSUCCESSFUL = "UPDATE_UNSUCCESSFUL"
    DELETING = "DELETING"
    READY = "READY"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusUpdateGatewayResponseOrStr: TypeAlias = Annotated[
    StatusUpdateGatewayResponse | str, open_enum_validator(StatusUpdateGatewayResponse)
]
