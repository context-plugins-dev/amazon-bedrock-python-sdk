from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatAmazonBedrockSessionsApi(str, Enum):
    """The image format for the screenshot. Defaults to PNG."""

    PNG = "PNG"

    __str__ = str.__str__


FormatAmazonBedrockSessionsApiOrStr: TypeAlias = Annotated[
    FormatAmazonBedrockSessionsApi | str, open_enum_validator(FormatAmazonBedrockSessionsApi)
]
