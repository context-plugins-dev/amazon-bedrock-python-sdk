from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantFbsmbl(str, Enum):
    """The current status of the recommendation."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusVariantFbsmblOrStr: TypeAlias = Annotated[StatusVariantFbsmbl | str, open_enum_validator(StatusVariantFbsmbl)]
