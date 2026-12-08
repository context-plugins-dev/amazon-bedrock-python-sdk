from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockRulesApi(str, Enum):
    """The current status of the rule."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusAmazonBedrockRulesApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockRulesApi | str, open_enum_validator(StatusAmazonBedrockRulesApi)
]
