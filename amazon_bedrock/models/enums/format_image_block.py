from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatImageBlock(str, Enum):
    """The format of the image."""

    PNG = "png"
    JPEG = "jpeg"
    GIF = "gif"
    WEBP = "webp"

    __str__ = str.__str__


FormatImageBlockOrStr: TypeAlias = Annotated[FormatImageBlock | str, open_enum_validator(FormatImageBlock)]
