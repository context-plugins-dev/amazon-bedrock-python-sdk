from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProjectStage(str, Enum):
    DEVELOPMENT = "DEVELOPMENT"
    LIVE = "LIVE"

    __str__ = str.__str__


ProjectStageOrStr: TypeAlias = Annotated[ProjectStage | str, open_enum_validator(ProjectStage)]
