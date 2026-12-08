from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusKnowledgeBaseSummary(str, Enum):
    """The status of the knowledge base."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    UPDATING = "UPDATING"
    FAILED = "FAILED"
    DELETE_UNSUCCESSFUL = "DELETE_UNSUCCESSFUL"
    UPDATE_UNSUCCESSFUL = "UPDATE_UNSUCCESSFUL"

    __str__ = str.__str__


StatusKnowledgeBaseSummaryOrStr: TypeAlias = Annotated[
    StatusKnowledgeBaseSummary | str, open_enum_validator(StatusKnowledgeBaseSummary)
]
