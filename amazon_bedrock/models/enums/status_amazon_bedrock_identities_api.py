from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockIdentitiesApi(str, Enum):
    """The current status of the consent portal."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonBedrockIdentitiesApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockIdentitiesApi | str, open_enum_validator(StatusAmazonBedrockIdentitiesApi)
]
