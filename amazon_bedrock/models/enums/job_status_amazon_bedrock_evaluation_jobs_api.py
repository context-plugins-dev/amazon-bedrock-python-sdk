from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusAmazonBedrockEvaluationJobsApi(str, Enum):
    """The status of the evaluation job for deletion."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"
    STOPPING = "Stopping"
    STOPPED = "Stopped"
    DELETING = "Deleting"

    __str__ = str.__str__


JobStatusAmazonBedrockEvaluationJobsApiOrStr: TypeAlias = Annotated[
    JobStatusAmazonBedrockEvaluationJobsApi | str, open_enum_validator(JobStatusAmazonBedrockEvaluationJobsApi)
]
