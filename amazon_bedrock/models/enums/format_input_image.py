from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatInputImage(str, Enum):
    """The format of the input image. Supported formats include png, gif, jpeg, and webp."""

    PNG = "png"
    JPEG = "jpeg"
    GIF = "gif"
    WEBP = "webp"

    __str__ = str.__str__


FormatInputImageOrStr: TypeAlias = Annotated[FormatInputImage | str, open_enum_validator(FormatInputImage)]
