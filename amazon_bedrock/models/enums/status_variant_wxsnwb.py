from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantWxsnwb(str, Enum):
    """The status of the A/B test."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusVariantWxsnwbOrStr: TypeAlias = Annotated[StatusVariantWxsnwb | str, open_enum_validator(StatusVariantWxsnwb)]
