from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockModelImportJobsApi(str, Enum):
    """The status of the job. A successful job transitions from in-progress to completed when the imported model is
    ready to use. If the job failed, the failure message contains information about why the job failed."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"

    __str__ = str.__str__


StatusAmazonBedrockModelImportJobsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockModelImportJobsApi | str, open_enum_validator(StatusAmazonBedrockModelImportJobsApi)
]
