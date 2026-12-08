from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatImageBlockStart(str, Enum):
    """The format of the image data that will be streamed in subsequent delta events."""

    PNG = "png"
    JPEG = "jpeg"
    GIF = "gif"
    WEBP = "webp"

    __str__ = str.__str__


FormatImageBlockStartOrStr: TypeAlias = Annotated[
    FormatImageBlockStart | str, open_enum_validator(FormatImageBlockStart)
]
