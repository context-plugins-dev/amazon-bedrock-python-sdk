from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockMarketplaceModelApi(str, Enum):
    """The overall status of the endpoint in Amazon Bedrock Marketplace (e.g., ACTIVE, INACTIVE)."""

    REGISTERED = "REGISTERED"
    INCOMPATIBLE_ENDPOINT = "INCOMPATIBLE_ENDPOINT"

    __str__ = str.__str__


StatusAmazonBedrockMarketplaceModelApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockMarketplaceModelApi | str, open_enum_validator(StatusAmazonBedrockMarketplaceModelApi)
]
