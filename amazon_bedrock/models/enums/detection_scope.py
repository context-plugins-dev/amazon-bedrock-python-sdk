from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetectionScope(str, Enum):
    STANDARD = "STANDARD"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


DetectionScopeOrStr: TypeAlias = Annotated[DetectionScope | str, open_enum_validator(DetectionScope)]
