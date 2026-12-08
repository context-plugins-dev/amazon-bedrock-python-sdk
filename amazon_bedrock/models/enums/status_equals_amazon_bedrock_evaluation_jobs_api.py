from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEqualsAmazonBedrockEvaluationJobsApi(str, Enum):
    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"
    STOPPING = "Stopping"
    STOPPED = "Stopped"
    DELETING = "Deleting"

    __str__ = str.__str__


StatusEqualsAmazonBedrockEvaluationJobsApiOrStr: TypeAlias = Annotated[
    StatusEqualsAmazonBedrockEvaluationJobsApi | str, open_enum_validator(StatusEqualsAmazonBedrockEvaluationJobsApi)
]
