from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreating(str, Enum):
    """The current status of the payment manager. Possible values include CREATING, READY, UPDATING, DELETING,
    CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    READY = "READY"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusCreatingOrStr: TypeAlias = Annotated[StatusCreating | str, open_enum_validator(StatusCreating)]
