from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatGuardrailImageBlock(str, Enum):
    """The format details for the file type of the image blocked by the guardrail."""

    PNG = "png"
    JPEG = "jpeg"

    __str__ = str.__str__


FormatGuardrailImageBlockOrStr: TypeAlias = Annotated[
    FormatGuardrailImageBlock | str, open_enum_validator(FormatGuardrailImageBlock)
]
