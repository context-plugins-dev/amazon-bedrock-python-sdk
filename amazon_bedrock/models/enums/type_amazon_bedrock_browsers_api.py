from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockBrowsersApi(str, Enum):
    """The type of browser enterprise policy. Available values are MANAGED and RECOMMENDED."""

    MANAGED = "MANAGED"
    RECOMMENDED = "RECOMMENDED"

    __str__ = str.__str__


TypeAmazonBedrockBrowsersApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockBrowsersApi | str, open_enum_validator(TypeAmazonBedrockBrowsersApi)
]
