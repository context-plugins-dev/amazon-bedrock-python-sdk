from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantBwjuil(str, Enum):
    """The current status of the policy."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusVariantBwjuilOrStr: TypeAlias = Annotated[StatusVariantBwjuil | str, open_enum_validator(StatusVariantBwjuil)]
