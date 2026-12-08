from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateDatasetVersionResponse(str, Enum):
    """Always UPDATING immediately after this call. Poll GetDataset until status transitions to ACTIVE or
    UPDATE_FAILED."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusCreateDatasetVersionResponseOrStr: TypeAlias = Annotated[
    StatusCreateDatasetVersionResponse | str, open_enum_validator(StatusCreateDatasetVersionResponse)
]
