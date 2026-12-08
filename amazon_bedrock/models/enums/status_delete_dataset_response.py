from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteDatasetResponse(str, Enum):
    """The current status of the dataset after the delete request."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusDeleteDatasetResponseOrStr: TypeAlias = Annotated[
    StatusDeleteDatasetResponse | str, open_enum_validator(StatusDeleteDatasetResponse)
]
