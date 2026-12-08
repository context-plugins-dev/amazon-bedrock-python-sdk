from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeletePaymentSessionResponse(str, Enum):
    """The status of the deletion. Always DELETED for successful hard delete."""

    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusDeletePaymentSessionResponseOrStr: TypeAlias = Annotated[
    StatusDeletePaymentSessionResponse | str, open_enum_validator(StatusDeletePaymentSessionResponse)
]
