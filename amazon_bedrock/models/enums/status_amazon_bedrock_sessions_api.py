from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockSessionsApi(str, Enum):
    """The status of the action execution."""

    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonBedrockSessionsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockSessionsApi | str, open_enum_validator(StatusAmazonBedrockSessionsApi)
]
