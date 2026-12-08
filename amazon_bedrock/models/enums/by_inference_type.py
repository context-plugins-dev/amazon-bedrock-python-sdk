from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ByInferenceType(str, Enum):
    ON_DEMAND = "ON_DEMAND"
    PROVISIONED = "PROVISIONED"

    __str__ = str.__str__


ByInferenceTypeOrStr: TypeAlias = Annotated[ByInferenceType | str, open_enum_validator(ByInferenceType)]
