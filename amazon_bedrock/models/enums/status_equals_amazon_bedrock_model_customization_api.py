from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEqualsAmazonBedrockModelCustomizationApi(str, Enum):
    CREATING = "Creating"
    ACTIVE = "Active"
    FAILED = "Failed"

    __str__ = str.__str__


StatusEqualsAmazonBedrockModelCustomizationApiOrStr: TypeAlias = Annotated[
    StatusEqualsAmazonBedrockModelCustomizationApi | str,
    open_enum_validator(StatusEqualsAmazonBedrockModelCustomizationApi),
]
