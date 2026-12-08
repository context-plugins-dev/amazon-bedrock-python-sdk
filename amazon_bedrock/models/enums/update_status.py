from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateStatus(str, Enum):
    """Current status of the deployment update."""

    UPDATING = "Updating"
    UPDATE_COMPLETED = "UpdateCompleted"
    UPDATE_FAILED = "UpdateFailed"

    __str__ = str.__str__


UpdateStatusOrStr: TypeAlias = Annotated[UpdateStatus | str, open_enum_validator(UpdateStatus)]
