from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelStatusGetCustomModelResponse(str, Enum):
    """The current status of the custom model. Possible values include: Creating - The model is being created and
    validated. Active - The model has been successfully created and is ready for use. Failed - The model creation
    process failed. Check the failureMessage field for details."""

    ACTIVE = "Active"
    CREATING = "Creating"
    FAILED = "Failed"

    __str__ = str.__str__


ModelStatusGetCustomModelResponseOrStr: TypeAlias = Annotated[
    ModelStatusGetCustomModelResponse | str, open_enum_validator(ModelStatusGetCustomModelResponse)
]
