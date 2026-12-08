from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SynchronizationTypeUpdateRegistryRecordResponse(str, Enum):
    """The synchronization type of the updated registry record."""

    URL = "URL"

    __str__ = str.__str__


SynchronizationTypeUpdateRegistryRecordResponseOrStr: TypeAlias = Annotated[
    SynchronizationTypeUpdateRegistryRecordResponse | str,
    open_enum_validator(SynchronizationTypeUpdateRegistryRecordResponse),
]
