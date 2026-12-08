from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataDeletionPolicyKnowledgebasesDatasourcesRequestUpdateDataSource(str, Enum):
    """The data deletion policy for the data source that you want to update."""

    RETAIN = "RETAIN"
    DELETE = "DELETE"

    __str__ = str.__str__


DataDeletionPolicyKnowledgebasesDatasourcesRequestUpdateDataSourceOrStr: TypeAlias = Annotated[
    DataDeletionPolicyKnowledgebasesDatasourcesRequestUpdateDataSource | str,
    open_enum_validator(DataDeletionPolicyKnowledgebasesDatasourcesRequestUpdateDataSource),
]
