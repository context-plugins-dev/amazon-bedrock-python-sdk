from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlueprintStageFilter(str, Enum):
    DEVELOPMENT = "DEVELOPMENT"
    LIVE = "LIVE"
    ALL = "ALL"

    __str__ = str.__str__


BlueprintStageFilterOrStr: TypeAlias = Annotated[BlueprintStageFilter | str, open_enum_validator(BlueprintStageFilter)]
