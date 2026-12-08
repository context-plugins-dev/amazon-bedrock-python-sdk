from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationTypeDataAutomationLibraryIngestionJobSummary(str, Enum):
    UPSERT = "UPSERT"
    DELETE = "DELETE"

    __str__ = str.__str__


OperationTypeDataAutomationLibraryIngestionJobSummaryOrStr: TypeAlias = Annotated[
    OperationTypeDataAutomationLibraryIngestionJobSummary | str,
    open_enum_validator(OperationTypeDataAutomationLibraryIngestionJobSummary),
]
