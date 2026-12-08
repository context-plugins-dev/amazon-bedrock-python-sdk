from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockDatasetsApi(str, Enum):
    """Always CREATING immediately after this call. Poll GetDataset until status transitions to ACTIVE or
    CREATE_FAILED."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusAmazonBedrockDatasetsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockDatasetsApi | str, open_enum_validator(StatusAmazonBedrockDatasetsApi)
]
