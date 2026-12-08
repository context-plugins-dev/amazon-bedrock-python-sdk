from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEqualsAmazonBedrockOperationsApi(str, Enum):
    SUBMITTED = "Submitted"
    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"
    STOPPING = "Stopping"
    STOPPED = "Stopped"
    PARTIALLY_COMPLETED = "PartiallyCompleted"
    EXPIRED = "Expired"
    VALIDATING = "Validating"
    SCHEDULED = "Scheduled"

    __str__ = str.__str__


StatusEqualsAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    StatusEqualsAmazonBedrockOperationsApi | str, open_enum_validator(StatusEqualsAmazonBedrockOperationsApi)
]
