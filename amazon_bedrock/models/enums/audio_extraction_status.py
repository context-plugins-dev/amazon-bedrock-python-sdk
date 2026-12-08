from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AudioExtractionStatus(str, Enum):
    """Whether audio extraction is enabled or disabled."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


AudioExtractionStatusOrStr: TypeAlias = Annotated[
    AudioExtractionStatus | str, open_enum_validator(AudioExtractionStatus)
]
