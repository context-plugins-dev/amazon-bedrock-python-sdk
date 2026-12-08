from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorAmazonBedrockRulesApi(str, Enum):
    CONNECTION_ERROR = "CONNECTION_ERROR"
    FIRST_BYTE_TIMEOUT = "FIRST_BYTE_TIMEOUT"
    UNROUTABLE = "UNROUTABLE"

    __str__ = str.__str__


ErrorAmazonBedrockRulesApiOrStr: TypeAlias = Annotated[
    ErrorAmazonBedrockRulesApi | str, open_enum_validator(ErrorAmazonBedrockRulesApi)
]
