from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteGatewayRateLimitResponse(str, Enum):
    """The current status of the rate limit deletion."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusDeleteGatewayRateLimitResponseOrStr: TypeAlias = Annotated[
    StatusDeleteGatewayRateLimitResponse | str, open_enum_validator(StatusDeleteGatewayRateLimitResponse)
]
