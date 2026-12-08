from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataDeletionPolicy(str, Enum):
    """The data deletion policy for the data source."""

    RETAIN = "RETAIN"
    DELETE = "DELETE"

    __str__ = str.__str__


DataDeletionPolicyOrStr: TypeAlias = Annotated[DataDeletionPolicy | str, open_enum_validator(DataDeletionPolicy)]
