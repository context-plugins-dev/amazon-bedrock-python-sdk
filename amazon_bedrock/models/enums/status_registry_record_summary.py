from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRegistryRecordSummary(str, Enum):
    """The current status of the registry record."""

    DRAFT = "DRAFT"
    PENDING_APPROVAL = "PENDING_APPROVAL"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


StatusRegistryRecordSummaryOrStr: TypeAlias = Annotated[
    StatusRegistryRecordSummary | str, open_enum_validator(StatusRegistryRecordSummary)
]
