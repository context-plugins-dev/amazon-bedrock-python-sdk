from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockConfigurationBundlesApi(str, Enum):
    """The status of the configuration bundle deletion operation."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusAmazonBedrockConfigurationBundlesApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockConfigurationBundlesApi | str, open_enum_validator(StatusAmazonBedrockConfigurationBundlesApi)
]
