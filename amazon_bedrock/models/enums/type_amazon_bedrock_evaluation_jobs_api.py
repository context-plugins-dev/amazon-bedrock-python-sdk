from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockEvaluationJobsApi(str, Enum):
    """The data type of the metadata attribute. The type determines how the attribute can be used in filter expressions
    and reranking."""

    STRING = "STRING"
    NUMBER = "NUMBER"
    BOOLEAN = "BOOLEAN"
    STRING_LIST = "STRING_LIST"

    __str__ = str.__str__


TypeAmazonBedrockEvaluationJobsApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockEvaluationJobsApi | str, open_enum_validator(TypeAmazonBedrockEvaluationJobsApi)
]
