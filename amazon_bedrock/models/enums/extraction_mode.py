from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExtractionMode(str, Enum):
    """Controls long-term memory extraction for this event. When set to SKIP, the event is stored in short-term memory
    but is excluded from long-term memory extraction. If not specified, the event is processed for extraction as
    usual."""

    SKIP = "SKIP"

    __str__ = str.__str__


ExtractionModeOrStr: TypeAlias = Annotated[ExtractionMode | str, open_enum_validator(ExtractionMode)]
