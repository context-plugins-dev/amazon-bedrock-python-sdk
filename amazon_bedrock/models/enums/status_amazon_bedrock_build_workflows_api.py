from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockBuildWorkflowsApi(str, Enum):
    """The current status of the build workflow (e.g., RUNNING, COMPLETED, FAILED, CANCELLED)."""

    SCHEDULED = "SCHEDULED"
    CANCEL_REQUESTED = "CANCEL_REQUESTED"
    PREPROCESSING = "PREPROCESSING"
    BUILDING = "BUILDING"
    TESTING = "TESTING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StatusAmazonBedrockBuildWorkflowsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockBuildWorkflowsApi | str, open_enum_validator(StatusAmazonBedrockBuildWorkflowsApi)
]
