from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatGuardrailConverseImageBlock(str, Enum):
    """The format details for the image type of the guardrail converse image block."""

    PNG = "png"
    JPEG = "jpeg"

    __str__ = str.__str__


FormatGuardrailConverseImageBlockOrStr: TypeAlias = Annotated[
    FormatGuardrailConverseImageBlock | str, open_enum_validator(FormatGuardrailConverseImageBlock)
]
