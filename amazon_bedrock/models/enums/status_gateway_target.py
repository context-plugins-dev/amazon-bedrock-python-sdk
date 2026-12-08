from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGatewayTarget(str, Enum):
    """The status of the gateway target."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    UPDATE_UNSUCCESSFUL = "UPDATE_UNSUCCESSFUL"
    DELETING = "DELETING"
    READY = "READY"
    FAILED = "FAILED"
    SYNCHRONIZING = "SYNCHRONIZING"
    SYNCHRONIZE_UNSUCCESSFUL = "SYNCHRONIZE_UNSUCCESSFUL"
    CREATE_PENDING_AUTH = "CREATE_PENDING_AUTH"
    UPDATE_PENDING_AUTH = "UPDATE_PENDING_AUTH"
    SYNCHRONIZE_PENDING_AUTH = "SYNCHRONIZE_PENDING_AUTH"

    __str__ = str.__str__


StatusGatewayTargetOrStr: TypeAlias = Annotated[StatusGatewayTarget | str, open_enum_validator(StatusGatewayTarget)]
