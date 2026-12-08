from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelStatus(str, Enum):
    """The current status of the custom model. Possible values include: Creating - The model is being created and
    validated. Active - The model has been successfully created and is ready for use. Failed - The model creation
    process failed."""

    ACTIVE = "Active"
    CREATING = "Creating"
    FAILED = "Failed"

    __str__ = str.__str__


ModelStatusOrStr: TypeAlias = Annotated[ModelStatus | str, open_enum_validator(ModelStatus)]
