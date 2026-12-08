from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageExtractionStatus(str, Enum):
    """Whether image extraction is enabled or disabled."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ImageExtractionStatusOrStr: TypeAlias = Annotated[
    ImageExtractionStatus | str, open_enum_validator(ImageExtractionStatus)
]
