from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SelectionModeAmazonBedrockEvaluationJobsApi(str, Enum):
    """The mode for selecting which metadata fields to include in the reranking process. Valid values are ALL (use all
    available metadata fields) or SELECTIVE (use only specified fields)."""

    SELECTIVE = "SELECTIVE"
    ALL = "ALL"

    __str__ = str.__str__


SelectionModeAmazonBedrockEvaluationJobsApiOrStr: TypeAlias = Annotated[
    SelectionModeAmazonBedrockEvaluationJobsApi | str, open_enum_validator(SelectionModeAmazonBedrockEvaluationJobsApi)
]
