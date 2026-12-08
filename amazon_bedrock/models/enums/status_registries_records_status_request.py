from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRegistriesRecordsStatusRequest(str, Enum):
    """The target status for the registry record."""

    DRAFT = "DRAFT"
    PENDING_APPROVAL = "PENDING_APPROVAL"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    DEPRECATED = "DEPRECATED"
    CREATING = "CREATING"
    UPDATING = "UPDATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"

    __str__ = str.__str__


StatusRegistriesRecordsStatusRequestOrStr: TypeAlias = Annotated[
    StatusRegistriesRecordsStatusRequest | str, open_enum_validator(StatusRegistriesRecordsStatusRequest)
]
