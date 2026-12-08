from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockMemoryrecordsApi(str, Enum):
    """The status of the memory record operation (e.g., SUCCEEDED, FAILED)."""

    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonBedrockMemoryrecordsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockMemoryrecordsApi | str, open_enum_validator(StatusAmazonBedrockMemoryrecordsApi)
]
