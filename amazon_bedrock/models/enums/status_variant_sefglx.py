from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantSefglx(str, Enum):
    """The current status of the AgentCore Runtime endpoint."""

    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    READY = "READY"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusVariantSefglxOrStr: TypeAlias = Annotated[StatusVariantSefglx | str, open_enum_validator(StatusVariantSefglx)]
