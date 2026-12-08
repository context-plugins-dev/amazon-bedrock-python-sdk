from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlueprintStage(str, Enum):
    DEVELOPMENT = "DEVELOPMENT"
    LIVE = "LIVE"

    __str__ = str.__str__


BlueprintStageOrStr: TypeAlias = Annotated[BlueprintStage | str, open_enum_validator(BlueprintStage)]
