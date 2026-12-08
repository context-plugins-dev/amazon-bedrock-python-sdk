from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetRegistryRecordResponse(str, Enum):
    """The current status of the registry record. Possible values include CREATING, DRAFT, APPROVED, PENDING_APPROVAL,
    REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED. A record transitions from CREATING to DRAFT, then
    to PENDING_APPROVAL (via SubmitRegistryRecordForApproval), and finally to APPROVED upon approval."""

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


StatusGetRegistryRecordResponseOrStr: TypeAlias = Annotated[
    StatusGetRegistryRecordResponse | str, open_enum_validator(StatusGetRegistryRecordResponse)
]
