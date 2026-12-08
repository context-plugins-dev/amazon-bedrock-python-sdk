from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DraftStatusGetDatasetResponse(str, Enum):
    """Publish synchronization state. Only authoritative when status is ACTIVE. MODIFIED indicates DRAFT has unpublished
    changes. UNMODIFIED indicates DRAFT matches the latest published version."""

    MODIFIED = "MODIFIED"
    UNMODIFIED = "UNMODIFIED"

    __str__ = str.__str__


DraftStatusGetDatasetResponseOrStr: TypeAlias = Annotated[
    DraftStatusGetDatasetResponse | str, open_enum_validator(DraftStatusGetDatasetResponse)
]
