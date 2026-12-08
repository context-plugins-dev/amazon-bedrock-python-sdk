from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceStage(str, Enum):
    """Source stage to copy from"""

    DEVELOPMENT = "DEVELOPMENT"
    LIVE = "LIVE"

    __str__ = str.__str__


SourceStageOrStr: TypeAlias = Annotated[SourceStage | str, open_enum_validator(SourceStage)]
