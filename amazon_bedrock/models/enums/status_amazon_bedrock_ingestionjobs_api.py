from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockIngestionjobsApi(str, Enum):
    """The status of the data ingestion job."""

    STARTING = "STARTING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusAmazonBedrockIngestionjobsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockIngestionjobsApi | str, open_enum_validator(StatusAmazonBedrockIngestionjobsApi)
]
