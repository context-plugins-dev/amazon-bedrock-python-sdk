from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListRegistries(str, Enum):
    CREATING = "CREATING"
    READY = "READY"
    UPDATING = "UPDATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusListRegistriesOrStr: TypeAlias = Annotated[StatusListRegistries | str, open_enum_validator(StatusListRegistries)]
