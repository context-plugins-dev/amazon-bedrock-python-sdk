from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockEvaluationsApi(str, Enum):
    """The current status of the batch evaluation."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_ERRORS = "COMPLETED_WITH_ERRORS"
    FAILED = "FAILED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusAmazonBedrockEvaluationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockEvaluationsApi | str, open_enum_validator(StatusAmazonBedrockEvaluationsApi)
]
