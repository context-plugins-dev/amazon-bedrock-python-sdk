from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRedshiftQueryEngineStorageConfiguration(str, Enum):
    """The data storage service to use."""

    REDSHIFT = "REDSHIFT"
    AWS_DATA_CATALOG = "AWS_DATA_CATALOG"

    __str__ = str.__str__


TypeRedshiftQueryEngineStorageConfigurationOrStr: TypeAlias = Annotated[
    TypeRedshiftQueryEngineStorageConfiguration | str, open_enum_validator(TypeRedshiftQueryEngineStorageConfiguration)
]
