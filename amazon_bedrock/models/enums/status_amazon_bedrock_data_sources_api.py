from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockDataSourcesApi(str, Enum):
    """The status of the data source. The following statuses are possible: Available – The data source has been created
    and is ready for ingestion into the knowledge base. Deleting – The data source is being deleted."""

    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    DELETE_UNSUCCESSFUL = "DELETE_UNSUCCESSFUL"
    CREATING = "CREATING"
    UPDATING = "UPDATING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonBedrockDataSourcesApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockDataSourcesApi | str, open_enum_validator(StatusAmazonBedrockDataSourcesApi)
]
