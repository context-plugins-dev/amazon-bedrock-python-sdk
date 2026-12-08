from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateRegistryRecordResponse(str, Enum):
    """The current status of the updated registry record. Possible values include CREATING, DRAFT, APPROVED,
    PENDING_APPROVAL, REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED."""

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


StatusUpdateRegistryRecordResponseOrStr: TypeAlias = Annotated[
    StatusUpdateRegistryRecordResponse | str, open_enum_validator(StatusUpdateRegistryRecordResponse)
]
