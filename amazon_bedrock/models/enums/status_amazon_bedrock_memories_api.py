from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockMemoriesApi(str, Enum):
    """The current status of the memory."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"
    DELETING = "DELETING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StatusAmazonBedrockMemoriesApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockMemoriesApi | str, open_enum_validator(StatusAmazonBedrockMemoriesApi)
]
