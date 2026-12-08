from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAmazonBedrockMemoryrecordsApi(str, Enum):
    """The action to apply to the existing record expiry configuration. Set to REMOVE to remove a previously configured
    expiry so that the records no longer expire. This value does not apply when creating records."""

    REMOVE = "REMOVE"

    __str__ = str.__str__


ActionAmazonBedrockMemoryrecordsApiOrStr: TypeAlias = Annotated[
    ActionAmazonBedrockMemoryrecordsApi | str, open_enum_validator(ActionAmazonBedrockMemoryrecordsApi)
]
