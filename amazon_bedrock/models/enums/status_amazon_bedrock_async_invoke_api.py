from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockAsyncInvokeApi(str, Enum):
    """The invocation's status."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"

    __str__ = str.__str__


StatusAmazonBedrockAsyncInvokeApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockAsyncInvokeApi | str, open_enum_validator(StatusAmazonBedrockAsyncInvokeApi)
]
