from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockExecutionsApi(str, Enum):
    """The current status of the flow execution. Flow executions time out after 24 hours."""

    RUNNING = "Running"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    TIMED_OUT = "TimedOut"
    ABORTED = "Aborted"

    __str__ = str.__str__


StatusAmazonBedrockExecutionsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockExecutionsApi | str, open_enum_validator(StatusAmazonBedrockExecutionsApi)
]
