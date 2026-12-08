from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAmazonBedrockMemoriesApi(str, Enum):
    """The action to apply to the existing record expiry (long-term memory time-to-live) configuration. Set to REMOVE to
    remove a previously configured time-to-live so that newer records no longer expire. This value is not applicable on
    create paths."""

    REMOVE = "REMOVE"

    __str__ = str.__str__


ActionAmazonBedrockMemoriesApiOrStr: TypeAlias = Annotated[
    ActionAmazonBedrockMemoriesApi | str, open_enum_validator(ActionAmazonBedrockMemoriesApi)
]
