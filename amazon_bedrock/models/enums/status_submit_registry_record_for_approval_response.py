from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSubmitRegistryRecordForApprovalResponse(str, Enum):
    """The resulting status of the registry record after submission."""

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


StatusSubmitRegistryRecordForApprovalResponseOrStr: TypeAlias = Annotated[
    StatusSubmitRegistryRecordForApprovalResponse | str,
    open_enum_validator(StatusSubmitRegistryRecordForApprovalResponse),
]
