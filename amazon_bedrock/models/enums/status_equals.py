from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEquals(str, Enum):
    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"

    __str__ = str.__str__


StatusEqualsOrStr: TypeAlias = Annotated[StatusEquals | str, open_enum_validator(StatusEquals)]
