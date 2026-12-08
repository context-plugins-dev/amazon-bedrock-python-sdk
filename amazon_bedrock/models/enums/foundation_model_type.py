from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FoundationModelType(str, Enum):
    """The type of foundation model to use. CUSTOM uses a specified model, MANAGED uses the service default."""

    CUSTOM = "CUSTOM"
    MANAGED = "MANAGED"

    __str__ = str.__str__


FoundationModelTypeOrStr: TypeAlias = Annotated[FoundationModelType | str, open_enum_validator(FoundationModelType)]
