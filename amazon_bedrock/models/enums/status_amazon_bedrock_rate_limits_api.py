from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockRateLimitsApi(str, Enum):
    """The current status of the rate limit."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusAmazonBedrockRateLimitsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockRateLimitsApi | str, open_enum_validator(StatusAmazonBedrockRateLimitsApi)
]
