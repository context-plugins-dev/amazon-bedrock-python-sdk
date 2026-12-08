from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateRegistryRecordStatusResponse(str, Enum):
    """The resulting status of the registry record."""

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


StatusUpdateRegistryRecordStatusResponseOrStr: TypeAlias = Annotated[
    StatusUpdateRegistryRecordStatusResponse | str, open_enum_validator(StatusUpdateRegistryRecordStatusResponse)
]
