from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RerankingModelTypeManagedSearchConfiguration(str, Enum):
    """The type of reranking model to use when reranking results retrieved from the managed search. Use CUSTOM to
    specify a model, MANAGED to use the service default, or NONE to disable reranking."""

    CUSTOM = "CUSTOM"
    MANAGED = "MANAGED"
    NONE = "NONE"

    __str__ = str.__str__


RerankingModelTypeManagedSearchConfigurationOrStr: TypeAlias = Annotated[
    RerankingModelTypeManagedSearchConfiguration | str,
    open_enum_validator(RerankingModelTypeManagedSearchConfiguration),
]
