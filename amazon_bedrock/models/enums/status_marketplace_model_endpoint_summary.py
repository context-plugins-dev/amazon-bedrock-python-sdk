from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMarketplaceModelEndpointSummary(str, Enum):
    """The overall status of the endpoint in Amazon Bedrock Marketplace."""

    REGISTERED = "REGISTERED"
    INCOMPATIBLE_ENDPOINT = "INCOMPATIBLE_ENDPOINT"

    __str__ = str.__str__


StatusMarketplaceModelEndpointSummaryOrStr: TypeAlias = Annotated[
    StatusMarketplaceModelEndpointSummary | str, open_enum_validator(StatusMarketplaceModelEndpointSummary)
]
