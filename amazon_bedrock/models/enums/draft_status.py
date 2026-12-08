from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DraftStatus(str, Enum):
    """Publish synchronization state. Only authoritative when status is ACTIVE."""

    MODIFIED = "MODIFIED"
    UNMODIFIED = "UNMODIFIED"

    __str__ = str.__str__


DraftStatusOrStr: TypeAlias = Annotated[DraftStatus | str, open_enum_validator(DraftStatus)]
