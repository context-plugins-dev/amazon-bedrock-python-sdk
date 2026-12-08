from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateRegistryRecordResponse(str, Enum):
    """The status of the registry record. Set to CREATING while the asynchronous workflow is in progress."""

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


StatusCreateRegistryRecordResponseOrStr: TypeAlias = Annotated[
    StatusCreateRegistryRecordResponse | str, open_enum_validator(StatusCreateRegistryRecordResponse)
]
