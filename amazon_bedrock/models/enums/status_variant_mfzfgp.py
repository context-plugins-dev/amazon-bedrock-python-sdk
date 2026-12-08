from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantMfzfgp(str, Enum):
    """The current status of the dataset."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusVariantMfzfgpOrStr: TypeAlias = Annotated[StatusVariantMfzfgp | str, open_enum_validator(StatusVariantMfzfgp)]
