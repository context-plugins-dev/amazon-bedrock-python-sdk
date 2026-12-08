from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockModelCopyJobsApi(str, Enum):
    """The status of the model copy job."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"

    __str__ = str.__str__


StatusAmazonBedrockModelCopyJobsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockModelCopyJobsApi | str, open_enum_validator(StatusAmazonBedrockModelCopyJobsApi)
]
