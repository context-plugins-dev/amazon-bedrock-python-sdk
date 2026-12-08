from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InferenceTypesSupported(str, Enum):
    ON_DEMAND = "ON_DEMAND"
    PROVISIONED = "PROVISIONED"

    __str__ = str.__str__


InferenceTypesSupportedOrStr: TypeAlias = Annotated[
    InferenceTypesSupported | str, open_enum_validator(InferenceTypesSupported)
]
