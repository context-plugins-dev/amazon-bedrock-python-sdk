from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantQjijsl(str, Enum):
    """The current status of the registry. Possible values include CREATING, READY, UPDATING, CREATE_FAILED,
    UPDATE_FAILED, DELETING, and DELETE_FAILED."""

    CREATING = "CREATING"
    READY = "READY"
    UPDATING = "UPDATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusVariantQjijslOrStr: TypeAlias = Annotated[StatusVariantQjijsl | str, open_enum_validator(StatusVariantQjijsl)]
