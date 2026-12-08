from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProjectType(str, Enum):
    ASYNC = "ASYNC"
    SYNC = "SYNC"

    __str__ = str.__str__


ProjectTypeOrStr: TypeAlias = Annotated[ProjectType | str, open_enum_validator(ProjectType)]
