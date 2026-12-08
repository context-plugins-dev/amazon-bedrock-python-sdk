from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusAmazonBedrockLibraryIngestionJobsApi(str, Enum):
    """The status of the DataAutomationLibraryIngestionJob"""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_ERRORS = "COMPLETED_WITH_ERRORS"
    FAILED = "FAILED"

    __str__ = str.__str__


JobStatusAmazonBedrockLibraryIngestionJobsApiOrStr: TypeAlias = Annotated[
    JobStatusAmazonBedrockLibraryIngestionJobsApi | str,
    open_enum_validator(JobStatusAmazonBedrockLibraryIngestionJobsApi),
]
