from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationType(str, Enum):
    """The operation associated with DataAutomationLibraryIngestionJob"""

    UPSERT = "UPSERT"
    DELETE = "DELETE"

    __str__ = str.__str__


OperationTypeOrStr: TypeAlias = Annotated[OperationType | str, open_enum_validator(OperationType)]
