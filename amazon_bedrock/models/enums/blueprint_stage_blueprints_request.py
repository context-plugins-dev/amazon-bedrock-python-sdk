from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlueprintStageBlueprintsRequest(str, Enum):
    """Optional field to get a specific Blueprint stage"""

    DEVELOPMENT = "DEVELOPMENT"
    LIVE = "LIVE"

    __str__ = str.__str__


BlueprintStageBlueprintsRequestOrStr: TypeAlias = Annotated[
    BlueprintStageBlueprintsRequest | str, open_enum_validator(BlueprintStageBlueprintsRequest)
]
