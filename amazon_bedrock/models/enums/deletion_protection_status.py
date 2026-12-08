from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeletionProtectionStatus(str, Enum):
    """Enable or disable deletion protection for the connector."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DeletionProtectionStatusOrStr: TypeAlias = Annotated[
    DeletionProtectionStatus | str, open_enum_validator(DeletionProtectionStatus)
]
