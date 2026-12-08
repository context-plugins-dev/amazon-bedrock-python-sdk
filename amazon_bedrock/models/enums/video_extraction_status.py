from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VideoExtractionStatus(str, Enum):
    """Whether video extraction is enabled or disabled."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


VideoExtractionStatusOrStr: TypeAlias = Annotated[
    VideoExtractionStatus | str, open_enum_validator(VideoExtractionStatus)
]
