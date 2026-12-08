from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationTypeDataAutomationLibrariesLibraryIngestionJobsRequest(str, Enum):
    """The operation to be performed by DataAutomationLibraryIngestionJob"""

    UPSERT = "UPSERT"
    DELETE = "DELETE"

    __str__ = str.__str__


OperationTypeDataAutomationLibrariesLibraryIngestionJobsRequestOrStr: TypeAlias = Annotated[
    OperationTypeDataAutomationLibrariesLibraryIngestionJobsRequest | str,
    open_enum_validator(OperationTypeDataAutomationLibrariesLibraryIngestionJobsRequest),
]
