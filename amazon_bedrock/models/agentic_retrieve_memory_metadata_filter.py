from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_memory_metadata_filter_left import (
    AgenticRetrieveMemoryMetadataFilterLeft,
    AgenticRetrieveMemoryMetadataFilterLeftDict,
)
from .agentic_retrieve_memory_metadata_filter_right import (
    AgenticRetrieveMemoryMetadataFilterRight,
    AgenticRetrieveMemoryMetadataFilterRightDict,
)
from .enums.operator_amazon_bedrock_operations_api import OperatorAmazonBedrockOperationsApiOrStr


class AgenticRetrieveMemoryMetadataFilter(SdkBaseModel):
    left: AgenticRetrieveMemoryMetadataFilterLeft
    """Exactly one member is set."""

    operator: OperatorAmazonBedrockOperationsApiOrStr
    """The relationship that the metadata key and value must have for a memory record to match."""

    right: Optional[AgenticRetrieveMemoryMetadataFilterRight] = UNSET
    """Exactly one member is set."""


class AgenticRetrieveMemoryMetadataFilterDict(TypedDict):
    left: AgenticRetrieveMemoryMetadataFilterLeftDict
    operator: OperatorAmazonBedrockOperationsApiOrStr
    right: NotRequired[AgenticRetrieveMemoryMetadataFilterRightDict]
