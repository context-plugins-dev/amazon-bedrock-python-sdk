from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockModelCustomizationApi(str, Enum):
    """The status of the custom model deployment. Possible values are CREATING, ACTIVE, and FAILED."""

    CREATING = "Creating"
    ACTIVE = "Active"
    FAILED = "Failed"

    __str__ = str.__str__


StatusAmazonBedrockModelCustomizationApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockModelCustomizationApi | str, open_enum_validator(StatusAmazonBedrockModelCustomizationApi)
]
