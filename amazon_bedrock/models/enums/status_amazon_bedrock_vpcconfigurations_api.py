from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockVpcconfigurationsApi(str, Enum):
    """The current status of the VPC configuration. Immediately after creation this is CREATING."""

    CREATING = "CREATING"
    CREATED = "CREATED"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusAmazonBedrockVpcconfigurationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockVpcconfigurationsApi | str, open_enum_validator(StatusAmazonBedrockVpcconfigurationsApi)
]
