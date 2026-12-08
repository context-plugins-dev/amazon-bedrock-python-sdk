from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResolutionMode(str, Enum):
    """Specifies how the resource target is resolved."""

    PUBLIC = "PUBLIC"
    IN_VPC = "IN_VPC"

    __str__ = str.__str__


ResolutionModeOrStr: TypeAlias = Annotated[ResolutionMode | str, open_enum_validator(ResolutionMode)]
