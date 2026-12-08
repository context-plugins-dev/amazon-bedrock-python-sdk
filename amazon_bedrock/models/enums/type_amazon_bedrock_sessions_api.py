from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockSessionsApi(str, Enum):
    """The enterprise policy type. See BrowserEnterprisePolicyType."""

    MANAGED = "MANAGED"
    RECOMMENDED = "RECOMMENDED"

    __str__ = str.__str__


TypeAmazonBedrockSessionsApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockSessionsApi | str, open_enum_validator(TypeAmazonBedrockSessionsApi)
]
