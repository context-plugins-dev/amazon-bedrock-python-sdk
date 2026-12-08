from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMarketplaceModelEndpoint(str, Enum):
    """The overall status of the endpoint in Amazon Bedrock Marketplace (e.g., ACTIVE, INACTIVE)."""

    REGISTERED = "REGISTERED"
    INCOMPATIBLE_ENDPOINT = "INCOMPATIBLE_ENDPOINT"

    __str__ = str.__str__


StatusMarketplaceModelEndpointOrStr: TypeAlias = Annotated[
    StatusMarketplaceModelEndpoint | str, open_enum_validator(StatusMarketplaceModelEndpoint)
]
