from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventFilter(str, Enum):
    """The event filter condition to apply. Use this to filter sessions based on event presence."""

    HAS_EVENTS = "HAS_EVENTS"

    __str__ = str.__str__


EventFilterOrStr: TypeAlias = Annotated[EventFilter | str, open_enum_validator(EventFilter)]
