from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockRegistriesApi(str, Enum):
    """The current status of the registry, set to DELETING when deletion is initiated. For a list of all possible
    registry statuses, see the RegistryStatus data type."""

    CREATING = "CREATING"
    READY = "READY"
    UPDATING = "UPDATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusAmazonBedrockRegistriesApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockRegistriesApi | str, open_enum_validator(StatusAmazonBedrockRegistriesApi)
]
