from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockBlueprintsApi(str, Enum):
    DOCUMENT = "DOCUMENT"
    IMAGE = "IMAGE"
    AUDIO = "AUDIO"
    VIDEO = "VIDEO"

    __str__ = str.__str__


TypeAmazonBedrockBlueprintsApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockBlueprintsApi | str, open_enum_validator(TypeAmazonBedrockBlueprintsApi)
]
