from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeletePaymentManagerResponse(str, Enum):
    """The current status of the payment manager, set to DELETING when deletion is initiated. Possible values include
    CREATING, READY, UPDATING, DELETING, CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    READY = "READY"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusDeletePaymentManagerResponseOrStr: TypeAlias = Annotated[
    StatusDeletePaymentManagerResponse | str, open_enum_validator(StatusDeletePaymentManagerResponse)
]
