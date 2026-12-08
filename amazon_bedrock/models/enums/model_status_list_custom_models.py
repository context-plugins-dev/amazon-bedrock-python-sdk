from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelStatusListCustomModels(str, Enum):
    ACTIVE = "Active"
    CREATING = "Creating"
    FAILED = "Failed"

    __str__ = str.__str__


ModelStatusListCustomModelsOrStr: TypeAlias = Annotated[
    ModelStatusListCustomModels | str, open_enum_validator(ModelStatusListCustomModels)
]
