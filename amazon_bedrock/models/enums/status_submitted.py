from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSubmitted(str, Enum):
    """The status of the batch inference job. The following statuses are possible: Submitted – This job has been
    submitted to a queue for validation. Validating – This job is being validated for the requirements described in
    Format and upload your batch inference data. The criteria include the following: Your IAM service role has access to
    the Amazon S3 buckets containing your files. Your files are .jsonl files and each individual record is a JSON object
    in the correct format. Note that validation doesn't check if the modelInput value matches the request body for the
    model. Your files fulfill the req"""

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


StatusSubmittedOrStr: TypeAlias = Annotated[StatusSubmitted | str, open_enum_validator(StatusSubmitted)]
