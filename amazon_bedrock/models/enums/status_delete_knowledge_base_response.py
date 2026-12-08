from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteKnowledgeBaseResponse(str, Enum):
    """The status of the knowledge base and whether it has been successfully deleted."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    UPDATING = "UPDATING"
    FAILED = "FAILED"
    DELETE_UNSUCCESSFUL = "DELETE_UNSUCCESSFUL"
    UPDATE_UNSUCCESSFUL = "UPDATE_UNSUCCESSFUL"

    __str__ = str.__str__


StatusDeleteKnowledgeBaseResponseOrStr: TypeAlias = Annotated[
    StatusDeleteKnowledgeBaseResponse | str, open_enum_validator(StatusDeleteKnowledgeBaseResponse)
]
