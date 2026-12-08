from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SelectionModeAmazonBedrockFlowsApi(str, Enum):
    """The mode for selecting metadata fields for reranking."""

    SELECTIVE = "SELECTIVE"
    ALL = "ALL"

    __str__ = str.__str__


SelectionModeAmazonBedrockFlowsApiOrStr: TypeAlias = Annotated[
    SelectionModeAmazonBedrockFlowsApi | str, open_enum_validator(SelectionModeAmazonBedrockFlowsApi)
]
