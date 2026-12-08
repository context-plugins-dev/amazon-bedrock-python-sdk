from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockEvaluationJobsApi(str, Enum):
    """The current status of the evaluation job."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"
    STOPPING = "Stopping"
    STOPPED = "Stopped"
    DELETING = "Deleting"

    __str__ = str.__str__


StatusAmazonBedrockEvaluationJobsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockEvaluationJobsApi | str, open_enum_validator(StatusAmazonBedrockEvaluationJobsApi)
]
