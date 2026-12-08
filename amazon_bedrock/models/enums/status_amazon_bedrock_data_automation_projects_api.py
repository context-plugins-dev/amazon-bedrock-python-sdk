from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockDataAutomationProjectsApi(str, Enum):
    COMPLETED = "COMPLETED"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonBedrockDataAutomationProjectsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockDataAutomationProjectsApi | str,
    open_enum_validator(StatusAmazonBedrockDataAutomationProjectsApi),
]
