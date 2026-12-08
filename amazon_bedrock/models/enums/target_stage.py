from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetStage(str, Enum):
    """Target stage to copy to"""

    DEVELOPMENT = "DEVELOPMENT"
    LIVE = "LIVE"

    __str__ = str.__str__


TargetStageOrStr: TypeAlias = Annotated[TargetStage | str, open_enum_validator(TargetStage)]
